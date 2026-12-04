/* AE Study Archive — client-side renderer.
 *
 * Everything is driven by content/courses.json and each course's course.json.
 * Adding a course = add a folder under content/ + one entry in courses.json.
 * No build step: Markdown is fetched and rendered in the browser with
 * marked (Markdown), KaTeX (math) and Mermaid (diagrams).
 *
 * Routes (hash-based so GitHub Pages never 404s):
 *   #/                         home
 *   #/c/<course>               course landing page (index.md)
 *   #/c/<course>/<slug>        a page listed in course.json
 *   #/c/<course>/<slug>/<h>    same page, scrolled to heading id <h>
 *   #/c/<course>/todos         every [TODO: ...] marker in the course
 */
(function () {
  "use strict";

  const $content = document.getElementById("content");
  const $sidebar = document.getElementById("sidebar");
  const $toc = document.getElementById("toc");
  const $switch = document.getElementById("courseSwitch");

  const state = { courses: null, manifests: {}, textCache: {} };

  /* ------------------------------------------------------------ fetching */

  async function getText(url) {
    if (state.textCache[url] !== undefined) return state.textCache[url];
    const res = await fetch(url, { cache: "no-cache" });
    if (!res.ok) throw new Error(`${res.status} loading ${url}`);
    const txt = await res.text();
    state.textCache[url] = txt;
    return txt;
  }

  async function getCourses() {
    if (!state.courses) state.courses = JSON.parse(await getText("content/courses.json")).courses;
    return state.courses;
  }

  async function getManifest(courseId) {
    if (state.manifests[courseId]) return state.manifests[courseId];
    const courses = await getCourses();
    const entry = courses.find((c) => c.id === courseId);
    if (!entry) throw new Error(`Unknown course "${courseId}"`);
    const base = entry.path.replace(/\/$/, "");
    const m = JSON.parse(await getText(`${base}/course.json`));
    m.id = courseId;
    m.base = base;
    m.accent = m.accent || entry.accent || "sky";
    // flatten items for prev/next and lookup
    m.flat = [];
    (m.sections || []).forEach((sec) =>
      (sec.items || []).forEach((it) => {
        it.section = sec.title;
        it.type = it.type || "page";
        m.flat.push(it);
      })
    );
    state.manifests[courseId] = m;
    return m;
  }

  /* ------------------------------------------------------------ markdown */

  // Math is tokenized before Markdown sees it, so underscores and backslashes survive.
  const mathBlock = {
    name: "mathBlock",
    level: "block",
    start(src) { const i = src.indexOf("$$"); return i < 0 ? undefined : i; },
    tokenizer(src) {
      const m = /^\$\$([\s\S]+?)\$\$[ \t]*(?:\n|$)/.exec(src);
      if (m) return { type: "mathBlock", raw: m[0], text: m[1].trim() };
    },
    renderer(tok) { return `<div class="math-block">${tex(tok.text, true)}</div>\n`; },
  };
  const mathInline = {
    name: "mathInline",
    level: "inline",
    start(src) {
      // first unescaped "$" so "\\$" stays a literal dollar sign
      const m = /(^|[^\\])\$/.exec(src);
      return m ? m.index + m[1].length : undefined;
    },
    tokenizer(src) {
      // $...$ with no space just inside the delimiters; "$5" style prices are left alone
      const m = /^\$(?!\s)((?:\\\$|[^$\n])+?)(?<!\s)\$(?!\d)/.exec(src);
      if (m) return { type: "mathInline", raw: m[0], text: m[1] };
    },
    renderer(tok) { return tex(tok.text, false); },
  };
  const todoInline = {
    name: "todo",
    level: "inline",
    start(src) { const i = src.indexOf("[TODO"); return i < 0 ? undefined : i; },
    tokenizer(src) {
      const t = scanTodo(src, 0);
      if (t && t.start === 0) return { type: "todo", raw: src.slice(0, t.end), text: t.text };
    },
    renderer(tok) {
      // math inside a TODO is rendered; everything else is escaped
      const html = escapeHtml(tok.text).replace(/\$([^$]+)\$/g, (m, x) => tex(x.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">"), false));
      return `<span class="todo-mark">TODO: ${html}</span>`;
    },
  };

  // Finds "[TODO: ...]" starting at or after `from`, allowing nested [ ] inside (e.g. matrices in math).
  function scanTodo(src, from) {
    const start = src.indexOf("[TODO", from);
    if (start < 0) return null;
    let depth = 0;
    for (let i = start; i < src.length; i++) {
      const ch = src[i];
      if (ch === "\n") return null;
      if (ch === "[") depth++;
      else if (ch === "]" && --depth === 0) {
        const text = src.slice(start + 5, i).replace(/^:?\s*/, "");
        return { start, end: i + 1, text };
      }
    }
    return null;
  }

  function tex(src, display) {
    try {
      return katex.renderToString(src, {
        displayMode: display,
        throwOnError: false,
        strict: "ignore",
        trust: false,
        macros: {
          "\\dd": "\\mathrm{d}",
          "\\vec": "\\boldsymbol{#1}",
        },
      });
    } catch (e) {
      return `<span class="math-error">${escapeHtml(src)}</span>`;
    }
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  marked.use({ extensions: [mathBlock, mathInline, todoInline], gfm: true });

  function slugify(s) {
    return s.toLowerCase().replace(/<[^>]+>/g, "").replace(/[^\w\s-]/g, "").trim().replace(/\s+/g, "-").slice(0, 60) || "section";
  }

  // Render Markdown into an element, then fix up links, images, callouts, headings, diagrams.
  // ctx: { manifest, fileDir } so relative paths resolve against the Markdown file.
  async function renderMarkdown(md, el, ctx) {
    const { body, front } = splitFrontMatter(md);
    el.innerHTML = marked.parse(body);
    postProcess(el, ctx);
    return front; // Mermaid runs in mount(), once the element is in the document
  }

  // Minimal "key: value" front matter between --- lines. Used for status/sources metadata.
  function splitFrontMatter(md) {
    const m = /^---\n([\s\S]*?)\n---\n?/.exec(md);
    if (!m) return { body: md, front: {} };
    const front = {};
    m[1].split("\n").forEach((line) => {
      const kv = /^(\w[\w-]*):\s*(.*)$/.exec(line);
      if (kv) front[kv[1]] = kv[2].trim();
    });
    return { body: md.slice(m[0].length), front };
  }

  function postProcess(el, ctx) {
    // tables scroll horizontally on narrow screens
    el.querySelectorAll("table").forEach((t) => {
      if (t.parentElement.classList.contains("table-wrap")) return;
      const w = document.createElement("div");
      w.className = "table-wrap";
      t.replaceWith(w);
      w.appendChild(t);
    });

    // callouts: blockquote whose first line is [!NOTE] / [!DEF] / [!KEY] / [!WARN] / [!TODO]
    const labels = { NOTE: "Note", DEF: "Definition", KEY: "Key result", WARN: "Watch out", TODO: "To verify" };
    el.querySelectorAll("blockquote").forEach((bq) => {
      const p = bq.querySelector("p");
      if (!p) return;
      const m = /^\s*\[!(NOTE|DEF|KEY|WARN|TODO)\]\s*(.*)/.exec(p.innerHTML);
      if (!m) return;
      const kind = m[1];
      p.innerHTML = m[2].replace(/^<br>\s*/, "");
      if (!p.innerHTML.trim()) p.remove();
      const div = document.createElement("div");
      div.className = `callout ${kind.toLowerCase()}`;
      div.innerHTML = `<span class="callout-label">${labels[kind]}</span>` + bq.innerHTML;
      bq.replaceWith(div);
    });

    // "Term :: definition" paragraphs -> definition list (used on key-concept pages)
    el.querySelectorAll("p").forEach((p) => {
      const lines = p.innerHTML.split(/\n/);
      if (lines.length < 1 || !lines.every((l) => l.includes(" :: "))) return;
      const dl = document.createElement("dl");
      dl.className = "terms";
      lines.forEach((l) => {
        const i = l.indexOf(" :: ");
        dl.insertAdjacentHTML("beforeend", `<dt>${l.slice(0, i)}</dt><dd>${l.slice(i + 4)}</dd>`);
      });
      p.replaceWith(dl);
    });

    // "Where:" paragraph followed by a list of "$sym$: meaning" items -> symbol table
    el.querySelectorAll("p").forEach((p) => {
      if (p.textContent.trim() !== "Where:") return;
      const ul = p.nextElementSibling;
      if (!ul || ul.tagName !== "UL") return;
      const dl = document.createElement("dl");
      dl.className = "where";
      for (const li of ul.children) {
        const sym = document.createElement("dt");
        const def = document.createElement("dd");
        let split = false;
        // loose list items wrap their content in <p>
        const src = li.children.length === 1 && li.firstElementChild.tagName === "P" ? li.firstElementChild : li;
        for (const node of Array.from(src.childNodes)) {
          if (!split && node.nodeType === Node.TEXT_NODE && node.textContent.includes(":")) {
            const i = node.textContent.indexOf(":");
            sym.append(node.textContent.slice(0, i));
            def.append(node.textContent.slice(i + 1).replace(/^\s+/, ""));
            split = true;
          } else (split ? def : sym).append(node);
        }
        if (!split) {
          // a note with no "symbol:" prefix spans both columns
          def.append(...sym.childNodes);
          def.className = "where-note";
          dl.append(def);
        } else dl.append(sym, def);
      }
      const label = document.createElement("div");
      label.className = "where-label";
      label.textContent = "Where";
      const wrap = document.createElement("div");
      wrap.className = "where-block";
      wrap.append(label, dl);
      p.replaceWith(wrap);
      ul.remove();
    });

    // heading ids
    const used = new Set();
    el.querySelectorAll("h2, h3").forEach((h) => {
      let id = slugify(plainText(h));
      while (used.has(id)) id += "-x";
      used.add(id);
      h.id = id;
    });

    if (!ctx) return;

    // images: resolve relative to the Markdown file
    el.querySelectorAll("img").forEach((img) => {
      const src = img.getAttribute("src");
      if (src && !/^(https?:|data:|\/)/.test(src)) img.src = joinPath(ctx.fileDir, src);
      img.loading = "lazy";
      // ![alt](src "caption") -> figure with caption
      if (img.title && img.parentElement.tagName === "P" && img.parentElement.childNodes.length === 1) {
        const fig = document.createElement("figure");
        fig.innerHTML = img.outerHTML + `<figcaption>${escapeHtml(img.title)}</figcaption>`;
        fig.querySelector("img").removeAttribute("title");
        img.parentElement.replaceWith(fig);
      }
    });

    // links: "something.md" or "something.md#heading" -> hash route if listed in the manifest
    el.querySelectorAll("a[href]").forEach((a) => {
      const href = a.getAttribute("href");
      if (/^https?:/.test(href)) { a.target = "_blank"; a.rel = "noopener"; return; }
      const m = /^([^#]+\.md)(?:#(.*))?$/.exec(href);
      if (!m || !ctx.manifest) return;
      const target = joinPath(ctx.fileDir, m[1]).replace(ctx.manifest.base + "/", "");
      const item = ctx.manifest.flat.find((it) => it.file === target);
      if (item) a.setAttribute("href", `#/c/${ctx.manifest.id}/${item.slug}${m[2] ? "/" + m[2] : ""}`);
      else if (target === "index.md") a.setAttribute("href", `#/c/${ctx.manifest.id}`);
    });
  }

  // Heading text without KaTeX's hidden MathML copy (which would duplicate the TeX source).
  function plainText(h) {
    const c = h.cloneNode(true);
    c.querySelectorAll(".katex-mathml").forEach((n) => n.remove());
    return c.textContent;
  }
  function headingHtml(h) {
    const c = h.cloneNode(true);
    c.querySelectorAll(".katex-mathml").forEach((n) => n.remove());
    return c.innerHTML;
  }

  function joinPath(dir, rel) {
    const parts = (dir ? dir.split("/") : []).concat(rel.split("/"));
    const out = [];
    parts.forEach((p) => {
      if (p === "" || p === ".") return;
      if (p === "..") out.pop();
      else out.push(p);
    });
    return out.join("/");
  }

  let mermaidReady = false;
  async function renderMermaid(el) {
    const blocks = el.querySelectorAll("pre > code.language-mermaid");
    if (!blocks.length || typeof mermaid === "undefined" || !el.isConnected) return;
    if (!mermaidReady) {
      mermaid.initialize({
        startOnLoad: false,
        theme: "base",
        securityLevel: "strict",
        fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, sans-serif",
        themeVariables: {
          darkMode: true,
          background: "#121416",
          primaryColor: "#20252a",
          primaryTextColor: "#dadfe4",
          primaryBorderColor: getAccent(),
          secondaryColor: "#1b2024",
          tertiaryColor: "#191c1f",
          lineColor: "#8d959f",
          textColor: "#dadfe4",
          edgeLabelBackground: "#121416",
          clusterBkg: "#16191c",
          clusterBorder: "#2a2f35",
          fontSize: "14px",
        },
      });
      mermaidReady = true;
    }
    const nodes = [];
    blocks.forEach((code) => {
      const div = document.createElement("div");
      div.className = "mermaid";
      div.textContent = code.textContent;
      code.parentElement.replaceWith(div);
      nodes.push(div);
    });
    try { await mermaid.run({ nodes }); }
    catch (e) { console.warn("Mermaid error", e); }
  }

  function getAccent() {
    return getComputedStyle(document.body).getPropertyValue("--accent").trim() || "#63a8e8";
  }

  /* ------------------------------------------------------------ chrome */

  async function renderSwitch(activeId) {
    const courses = await getCourses();
    $switch.innerHTML = courses
      .map((c) => `<a href="#/c/${c.id}" class="${c.id === activeId ? "active" : ""}" style="--c: var(--${c.accent || "sky"})" title="${escapeHtml(c.title)}">${escapeHtml(c.short || c.code)}</a>`)
      .join("");
  }

  function renderSidebar(m, activeSlug) {
    let n = 0;
    const html = [
      `<div class="course-head"><div class="course-code">${escapeHtml(m.code)}</div>`,
      `<a class="course-title" href="#/c/${m.id}">${escapeHtml(m.title)}</a>`,
      `<div class="course-term">${escapeHtml(m.term || "")}</div></div>`,
    ];
    (m.sections || []).forEach((sec) => {
      html.push(`<h4>${escapeHtml(sec.title)}</h4><ul>`);
      sec.items.forEach((it) => {
        const num = sec.numbered ? `<span class="num">${String(++n).padStart(2, "0")}</span>` : "";
        const st = it.status && it.status !== "draft" ? `<span class="status ${it.status}">${it.status}</span>` : "";
        html.push(`<li><a href="#/c/${m.id}/${it.slug}" class="${it.slug === activeSlug ? "active" : ""}">${num}<span>${escapeHtml(it.title)}</span>${st}</a></li>`);
      });
      html.push(`</ul>`);
      if (sec.numbered === false) n = 0;
    });
    html.push(`<h4>Maintenance</h4><ul><li><a href="#/c/${m.id}/todos" class="${activeSlug === "todos" ? "active" : ""}"><span>Open TODOs</span></a></li></ul>`);
    $sidebar.innerHTML = html.join("");
  }

  function renderToc(article) {
    const hs = article.querySelectorAll("h2, h3");
    if (hs.length < 3) { $toc.innerHTML = ""; return; }
    const route = location.hash.split("/").slice(0, 4).join("/");
    $toc.innerHTML = `<div class="toc-label">On this page</div>` +
      Array.from(hs).map((h) => `<a class="${h.tagName.toLowerCase()}" href="${route}/${h.id}" data-id="${h.id}">${headingHtml(h)}</a>`).join("");
    observeHeadings(hs);
  }

  let observer;
  function observeHeadings(hs) {
    if (observer) observer.disconnect();
    if (!("IntersectionObserver" in window)) return;
    observer = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        $toc.querySelectorAll("a").forEach((a) => a.classList.toggle("current", a.dataset.id === e.target.id));
      });
    }, { rootMargin: "-10% 0px -75% 0px" });
    hs.forEach((h) => observer.observe(h));
  }

  function setAccent(a) { document.body.dataset.accent = a || "sky"; }

  function pager(m, item) {
    const i = m.flat.indexOf(item);
    const prev = m.flat[i - 1], next = m.flat[i + 1];
    return `<nav class="pager">` +
      (prev ? `<a class="prev" href="#/c/${m.id}/${prev.slug}"><span>Previous</span>${escapeHtml(prev.title)}</a>` : "") +
      (next ? `<a class="next" href="#/c/${m.id}/${next.slug}"><span>Next</span>${escapeHtml(next.title)}</a>` : "") +
      `</nav>`;
  }

  /* ------------------------------------------------------------ views */

  async function viewHome() {
    document.body.classList.add("no-sidebar");
    setAccent("sky");
    await renderSwitch(null);
    document.title = "AE Study Archive";
    const courses = await getCourses();
    const art = document.createElement("article");
    await renderMarkdown(await getText("content/home.md"), art, { fileDir: "content" });

    // course table is generated from the registry so home.md never needs editing per course
    const rows = await Promise.all(courses.map(async (c) => {
      let count = "";
      try {
        const m = await getManifest(c.id);
        const notes = m.flat.filter((it) => it.kind === "notes").length;
        count = `${notes} topics`;
      } catch (e) { count = "manifest error"; }
      return `<tr style="--c: var(--${c.accent || "sky"})"><td class="ccode">${escapeHtml(c.code)}</td>` +
        `<td><a class="ctitle" href="#/c/${c.id}">${escapeHtml(c.title)}</a><div class="cdesc">${escapeHtml(c.description || "")}</div></td>` +
        `<td class="ccount">${escapeHtml(c.term || "")}<br>${count}</td></tr>`;
    }));
    const slot = art.querySelector("#course-list") || art;
    const table = document.createElement("table");
    table.className = "course-index";
    table.innerHTML = `<tbody>${rows.join("")}</tbody>`;
    slot.appendChild(table);
    mount(art, false);
  }

  async function viewCourse(courseId, slug, headingId) {
    document.body.classList.remove("no-sidebar");
    const m = await getManifest(courseId);
    setAccent(m.accent);
    await renderSwitch(courseId);
    renderSidebar(m, slug || null);

    if (slug === "todos") return viewTodos(m);

    let item, file;
    if (!slug) { file = m.index || "index.md"; }
    else {
      item = m.flat.find((it) => it.slug === slug);
      if (!item) throw new Error(`No page "${slug}" in ${m.code}`);
      file = item.file;
    }
    const path = `${m.base}/${file}`;
    const fileDir = path.split("/").slice(0, -1).join("/");
    const md = await getText(path);
    document.title = `${item ? item.title + " · " : ""}${m.code} · AE Study Archive`;

    const art = document.createElement("article");
    if (item && item.type === "flashcards") {
      await viewFlashcards(m, item, md, art, fileDir);
      mount(art, false);
      return;
    }

    const crumb = item ? `<div class="breadcrumb"><a href="#/c/${m.id}">${escapeHtml(m.code)}</a> / ${escapeHtml(item.section)}</div>` : "";
    const body = document.createElement("div");
    const front = await renderMarkdown(md, body, { manifest: m, fileDir });
    art.innerHTML = crumb;
    art.appendChild(body);

    // meta line from front matter: status, sources, updated
    const h1 = art.querySelector("h1");
    const metaBits = [];
    const status = front.status || (item && item.status);
    if (status) metaBits.push(`<span class="${status === "stub" ? "stub" : ""}">status: ${escapeHtml(status)}</span>`);
    if (front.sources) metaBits.push(`<span>sources: ${escapeHtml(front.sources)}</span>`);
    if (front.updated) metaBits.push(`<span>updated: ${escapeHtml(front.updated)}</span>`);
    if (h1 && metaBits.length) h1.insertAdjacentHTML("afterend", `<div class="meta">${metaBits.join("")}</div>`);

    if (item) art.insertAdjacentHTML("beforeend", pager(m, item));
    mount(art, item && item.wide);
    renderToc(art);
    if (headingId) {
      const h = document.getElementById(headingId);
      if (h) h.scrollIntoView();
    }
  }

  /* Flashcards file format (Markdown):
   *   # Deck name            -> optional grouping, used by the deck filter
   *   ## Question text       -> front of card (math allowed)
   *   answer paragraphs...   -> back of card, until the next ## or #
   */
  async function viewFlashcards(m, item, md, art, fileDir) {
    const { body } = splitFrontMatter(md);
    const cards = [];
    let deck = "All", intro = [], cur = null;
    body.split("\n").forEach((line) => {
      const h1 = /^# (.*)/.exec(line), h2 = /^## (.*)/.exec(line);
      if (h1) { deck = h1[1].trim(); cur = null; return; }
      if (h2) { cur = { deck, q: h2[1].trim(), a: [] }; cards.push(cur); return; }
      if (cur) cur.a.push(line); else intro.push(line);
    });
    const decks = Array.from(new Set(cards.map((c) => c.deck)));

    art.innerHTML = `<div class="breadcrumb"><a href="#/c/${m.id}">${escapeHtml(m.code)}</a> / ${escapeHtml(item.section)}</div><h1>${escapeHtml(item.title)}</h1>`;
    const introEl = document.createElement("div");
    await renderMarkdown(intro.join("\n"), introEl, { manifest: m, fileDir });
    introEl.querySelectorAll("h1").forEach((h) => h.remove());
    art.appendChild(introEl);

    const ui = document.createElement("div");
    ui.innerHTML = `
      <div class="fc-controls">
        <select id="fcDeck" aria-label="Deck">${["All decks"].concat(decks).map((d, i) => `<option value="${i ? escapeHtml(d) : ""}">${escapeHtml(d)}</option>`).join("")}</select>
        <button class="btn" id="fcShuffle" type="button">Shuffle</button>
        <button class="btn" id="fcMode" type="button">List view</button>
        <span class="fc-count" id="fcCount"></span>
      </div>
      <div id="fcStage"></div>`;
    art.appendChild(ui);

    let order = cards.slice(), idx = 0, listMode = false;
    const $stage = ui.querySelector("#fcStage"), $count = ui.querySelector("#fcCount");

    function filtered() {
      const d = ui.querySelector("#fcDeck").value;
      return order.filter((c) => !d || c.deck === d);
    }
    function qHtml(c) { return marked.parseInline(c.q); }
    function aHtml(c) {
      const tmp = document.createElement("div");
      tmp.innerHTML = marked.parse(c.a.join("\n"));
      postProcess(tmp, { manifest: m, fileDir });
      return tmp.innerHTML;
    }
    function draw() {
      const list = filtered();
      if (!list.length) { $stage.innerHTML = `<p class="loading">No cards in this deck.</p>`; $count.textContent = ""; return; }
      if (listMode) {
        $count.textContent = `${list.length} cards`;
        $stage.innerHTML = `<div class="fc-list">` + list.map((c) => `<div class="fc-item"><div class="fc-deck">${escapeHtml(c.deck)}</div><div class="fc-q">${qHtml(c)}</div><div>${aHtml(c)}</div></div>`).join("") + `</div>`;
        renderMermaid($stage);
        return;
      }
      idx = Math.max(0, Math.min(idx, list.length - 1));
      const c = list[idx];
      $count.textContent = `${idx + 1} / ${list.length}`;
      $stage.innerHTML = `
        <div class="fc-card">
          <div class="fc-deck">${escapeHtml(c.deck)}</div>
          <div class="fc-q">${qHtml(c)}</div>
          <div class="fc-a" hidden>${aHtml(c)}</div>
        </div>
        <div class="fc-controls">
          <button class="btn" id="fcPrev" type="button" ${idx === 0 ? "disabled" : ""}>← Prev</button>
          <button class="btn primary" id="fcFlip" type="button">Show answer</button>
          <button class="btn" id="fcNext" type="button" ${idx === list.length - 1 ? "disabled" : ""}>Next →</button>
        </div>
        <div class="fc-hint">keys: space = flip, ← / → = prev / next</div>`;
      $stage.querySelector("#fcPrev").onclick = () => { idx--; draw(); };
      $stage.querySelector("#fcNext").onclick = () => { idx++; draw(); };
      $stage.querySelector("#fcFlip").onclick = flip;
      renderMermaid($stage);
    }
    function flip() {
      const a = $stage.querySelector(".fc-a"), b = $stage.querySelector("#fcFlip");
      if (!a) return;
      a.hidden = !a.hidden;
      b.textContent = a.hidden ? "Show answer" : "Hide answer";
    }
    ui.querySelector("#fcDeck").onchange = () => { idx = 0; draw(); };
    ui.querySelector("#fcShuffle").onclick = () => {
      for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
      idx = 0; draw();
    };
    ui.querySelector("#fcMode").onclick = (e) => { listMode = !listMode; e.target.textContent = listMode ? "Card view" : "List view"; draw(); };

    keyHandler = (e) => {
      if (listMode || /INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) return;
      if (e.key === " ") { e.preventDefault(); flip(); }
      else if (e.key === "ArrowRight") { const n = $stage.querySelector("#fcNext"); if (n && !n.disabled) n.click(); }
      else if (e.key === "ArrowLeft") { const p = $stage.querySelector("#fcPrev"); if (p && !p.disabled) p.click(); }
    };
    draw();
    $toc.innerHTML = "";
  }

  // Collects every [TODO: ...] marker across the course so unverified items are easy to find.
  async function viewTodos(m) {
    document.title = `Open TODOs · ${m.code} · AE Study Archive`;
    const art = document.createElement("article");
    const files = [{ title: "Course overview", file: m.index || "index.md", slug: "" }].concat(m.flat);
    const found = [];
    await Promise.all(files.map(async (it) => {
      try {
        const txt = await getText(`${m.base}/${it.file}`);
        txt.split("\n").forEach((line, i) => {
          let t, from = 0;
          while ((t = scanTodo(line, from))) { found.push({ it, line: i + 1, text: t.text }); from = t.end; }
        });
      } catch (e) { /* missing file is reported on its own page */ }
    }));
    found.sort((a, b) => m.flat.indexOf(a.it) - m.flat.indexOf(b.it) || a.line - b.line);
    art.innerHTML = `<div class="breadcrumb"><a href="#/c/${m.id}">${escapeHtml(m.code)}</a> / Maintenance</div>
      <h1>Open TODOs</h1>
      <p class="lede">${found.length} unverified items in this course. Each one is a <code>[TODO: …]</code> marker in a Markdown file; delete the marker once the item is checked against lecture notes or the textbook.</p>
      <ul class="todo-list">${found.map((f) =>
        `<li>${marked.parseInline(f.text)}<span class="where"><a href="#/c/${m.id}${f.it.slug ? "/" + f.it.slug : ""}">${escapeHtml(f.it.title)}</a> · ${escapeHtml(f.it.file)}:${f.line}</span></li>`).join("")}</ul>`;
    mount(art, false);
    $toc.innerHTML = "";
  }

  /* ------------------------------------------------------------ router */

  let keyHandler = null;
  document.addEventListener("keydown", (e) => keyHandler && keyHandler(e));

  function mount(art, wide) {
    $content.classList.toggle("wide", !!wide);
    $content.innerHTML = "";
    $content.appendChild(art);
    renderMermaid(art);
  }

  async function route() {
    keyHandler = null;
    document.body.classList.remove("nav-open");
    const parts = location.hash.replace(/^#\/?/, "").split("/").filter(Boolean).map(decodeURIComponent);
    const sameCourse = parts[0] === "c" && $content.dataset.route && $content.dataset.route.split("|")[0] === parts[1] && $content.dataset.route.split("|")[1] === (parts[2] || "");
    if (sameCourse && parts[3]) {
      // only the heading changed: scroll instead of re-rendering
      const h = document.getElementById(parts[3]);
      if (h) { h.scrollIntoView({ behavior: "smooth" }); return; }
    }
    $toc.innerHTML = "";
    try {
      if (parts[0] === "c" && parts[1]) {
        await viewCourse(parts[1], parts[2], parts[3]);
        $content.dataset.route = `${parts[1]}|${parts[2] || ""}`;
      } else {
        await viewHome();
        $content.dataset.route = "";
      }
      if (!parts[3]) window.scrollTo(0, 0);
    } catch (e) {
      console.error(e);
      $content.innerHTML = `<article><h1>Not found</h1><p class="error">${escapeHtml(e.message)}</p><p><a href="#/">Back to the course list</a></p></article>`;
    }
  }

  document.getElementById("navToggle").addEventListener("click", (e) => {
    const open = document.body.classList.toggle("nav-open");
    e.currentTarget.setAttribute("aria-expanded", open);
  });

  window.addEventListener("hashchange", route);
  route();
})();
