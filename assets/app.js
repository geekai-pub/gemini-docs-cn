(() => {
  "use strict";

  const body = document.body;
  const BASE = body.dataset.base || "";
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  /* ---------------- 主题 ---------------- */
  const THEME_KEY = "aistudio-docs-theme";
  const themeBtn = $("#themeBtn");
  const mediaDark = window.matchMedia("(prefers-color-scheme: dark)");

  function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    if (themeBtn) {
      themeBtn.innerHTML = theme === "dark" ? themeBtn.dataset.iconSun : themeBtn.dataset.iconMoon;
      themeBtn.setAttribute("aria-label", theme === "dark" ? "切换浅色模式" : "切换深色模式");
    }
    const meta = document.querySelector('meta[name="color-scheme"]');
    if (meta) meta.content = theme === "dark" ? "dark" : "light";
  }

  if (themeBtn) {
    themeBtn.dataset.iconSun = themeBtn.innerHTML;
    themeBtn.dataset.iconMoon = themeBtn.dataset.iconSun;
  }
  let savedTheme = null;
  try {
    savedTheme = localStorage.getItem(THEME_KEY);
  } catch (e) {}
  applyTheme(savedTheme || (mediaDark.matches ? "dark" : "light"));
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      applyTheme(next);
      try {
        localStorage.setItem(THEME_KEY, next);
      } catch (e) {}
    });
  }
  // 主题切换按钮图标（内联 SVG，避免额外请求）
  if (themeBtn) {
    const moon =
      '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.39 5.39 0 0 1-4.4 2.26 5.4 5.4 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z" fill="currentColor"/></svg>';
    const sun =
      '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM2 13h2a1 1 0 0 0 0-2H2a1 1 0 0 0 0 2zm18 0h2a1 1 0 0 0 0-2h-2a1 1 0 0 0 0 2zM11 2v2a1 1 0 0 0 2 0V2a1 1 0 0 0-2 0zm0 18v2a1 1 0 0 0 2 0v-2a1 1 0 0 0-2 0zM5.6 7 4.2 5.6 2.8 7l1.4 1.4L5.6 7zm12.8 12.8 1.4 1.4 1.4-1.4-1.4-1.4-1.4 1.4zM6.4 18.4 5 19.8 6.4 21.2 7.8 19.8l-1.4-1.4zM19.2 4.2l-1.4 1.4L19.2 7l1.4-1.4-1.4-1.4z" fill="currentColor"/></svg>';
    applyTheme(document.documentElement.dataset.theme);
    themeBtn.dataset.iconSun = sun;
    themeBtn.dataset.iconMoon = moon;
    if (document.documentElement.dataset.theme === "dark") themeBtn.innerHTML = sun;
  }

  /* ---------------- 顶栏阴影 ---------------- */
  const topbar = $("#topbar");
  const onScroll = () => {
    if (topbar) topbar.classList.toggle("scrolled", window.scrollY > 4);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------------- 抽屉导航 ---------------- */
  const drawer = $("#drawer");
  const scrim = $("#scrim");
  const menuBtn = $("#menuBtn");
  const closeDrawerBtn = $("#closeDrawer");
  let lastFocus = null;

  if (drawer) drawer.inert = true;

  function openDrawer() {
    if (!drawer) return;
    lastFocus = document.activeElement;
    drawer.inert = false;
    drawer.classList.add("open");
    drawer.setAttribute("aria-hidden", "false");
    if (scrim) {
      scrim.hidden = false;
      requestAnimationFrame(() => scrim.classList.add("visible"));
    }
    body.classList.add("no-scroll");
    if (menuBtn) menuBtn.setAttribute("aria-expanded", "true");
    const first = drawer.querySelector(".nav-item.active") || drawer.querySelector(".nav-item");
    if (first) setTimeout(() => first.focus({ preventScroll: true }), 180);
  }

  function closeDrawer(restoreFocus = true) {
    if (!drawer) return;
    drawer.classList.remove("open");
    drawer.setAttribute("aria-hidden", "true");
    drawer.inert = true;
    body.classList.remove("no-scroll");
    if (menuBtn) menuBtn.setAttribute("aria-expanded", "false");
    if (scrim) {
      scrim.classList.remove("visible");
      setTimeout(() => {
        if (!drawer.classList.contains("open")) scrim.hidden = true;
      }, 200);
    }
    if (restoreFocus && lastFocus) lastFocus.focus({ preventScroll: true });
  }

  if (menuBtn) menuBtn.addEventListener("click", openDrawer);
  if (closeDrawerBtn) closeDrawerBtn.addEventListener("click", () => closeDrawer());
  if (scrim) scrim.addEventListener("click", () => closeDrawer());

  $$(".nav-group-title").forEach((btn) => {
    btn.addEventListener("click", () => {
      const group = btn.closest(".nav-group");
      const open = group.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  /* ---------------- Tabs ---------------- */
  function activateTab(tab) {
    const targetId = tab.dataset.tabTarget;
    if (!targetId) return;
    const container = tab.closest(".tabs");
    if (!container) return;
    $$(".tab", container).forEach((t) => {
      t.classList.toggle("active", t === tab);
      t.setAttribute("aria-selected", t === tab ? "true" : "false");
    });
    $$(".tab-panel", container).forEach((panel) => {
      const active = panel.id === targetId;
      panel.classList.toggle("active", active);
      if (active) panel.removeAttribute("hidden");
      else panel.setAttribute("hidden", "");
    });
  }
  document.addEventListener("click", (event) => {
    const tab = event.target.closest(".tab[data-tab-target]");
    if (tab) activateTab(tab);
  });

  /* ---------------- 复制代码 ---------------- */
  document.addEventListener("click", async (event) => {
    const btn = event.target.closest(".copy-btn");
    if (!btn) return;
    const figure = btn.closest(".code-block");
    const code = figure ? figure.querySelector("code") : null;
    if (!code) return;
    const text = code.textContent;
    try {
      await navigator.clipboard.writeText(text);
    } catch (e) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    const label = btn.querySelector("span");
    btn.classList.add("copied");
    if (label) label.textContent = "已复制";
    setTimeout(() => {
      btn.classList.remove("copied");
      if (label) label.textContent = "复制";
    }, 1600);
  });

  /* ---------------- 轻量语法高亮 ---------------- */
  const LANG_PATTERNS = {
    python: [
      ["tok-com", /#[^\n]*/],
      ["tok-str", /"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'/],
      ["tok-kw", /\b(?:def|class|import|from|return|if|elif|else|for|while|in|with|as|try|except|finally|raise|pass|lambda|yield|not|and|or|is|None|True|False|await|async|global|del|assert|break|continue)\b/],
      ["tok-num", /\b\d+(?:\.\d+)?\b/],
    ],
    javascript: [
      ["tok-com", /\/\/[^\n]*|\/\*[\s\S]*?\*\//],
      ["tok-str", /`(?:\\.|[^`\\])*`|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'/],
      ["tok-kw", /\b(?:const|let|var|function|return|import|from|export|default|async|await|new|if|else|for|while|of|in|class|extends|try|catch|finally|throw|typeof|instanceof|null|undefined|true|false)\b/],
      ["tok-num", /\b\d+(?:\.\d+)?\b/],
    ],
    typescript: [
      ["tok-com", /\/\/[^\n]*|\/\*[\s\S]*?\*\//],
      ["tok-str", /`(?:\\.|[^`\\])*`|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'/],
      ["tok-kw", /\b(?:const|let|var|function|return|import|from|export|default|async|await|new|if|else|for|while|of|in|class|extends|interface|type|implements|try|catch|finally|throw|typeof|null|undefined|true|false)\b/],
      ["tok-num", /\b\d+(?:\.\d+)?\b/],
    ],
    bash: [
      ["tok-com", /(?:^|\s)#[^\n]*/],
      ["tok-str", /"(?:\\.|[^"\\])*"|'[^']*'/],
      ["tok-kw", /\b(?:curl|npx|npm|node|python|pip|export|cd|echo)\b/],
      ["tok-num", /\b\d+(?:\.\d+)?\b/],
    ],
    json: [
      ["tok-str", /"(?:\\.|[^"\\])*"(?=\s*:)/],
      ["tok-str", /"(?:\\.|[^"\\])*"/],
      ["tok-kw", /\b(?:true|false|null)\b/],
      ["tok-num", /-?\b\d+(?:\.\d+)?\b/],
    ],
    java: [
      ["tok-com", /\/\/[^\n]*|\/\*[\s\S]*?\*\//],
      ["tok-str", /"(?:\\.|[^"\\\n])*"/],
      ["tok-kw", /\b(?:public|private|static|void|class|new|import|return|if|else|for|while|try|catch|final|String|int|boolean)\b/],
      ["tok-num", /\b\d+(?:\.\d+)?\b/],
    ],
    go: [
      ["tok-com", /\/\/[^\n]*/],
      ["tok-str", /`[^`]*`|"(?:\\.|[^"\\\n])*"/],
      ["tok-kw", /\b(?:package|import|func|return|if|else|for|range|var|const|type|struct|interface|go|defer|nil|true|false)\b/],
      ["tok-num", /\b\d+(?:\.\d+)?\b/],
    ],
    http: [
      ["tok-kw", /\b(?:GET|POST|PUT|PATCH|DELETE|HTTP\/\d(?:\.\d)?)\b/],
      ["tok-str", /"(?:\\.|[^"\\\n])*"/],
      ["tok-num", /\b\d{3}\b/],
    ],
  };

  function escapeHTML(text) {
    return text
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function highlightCode(codeEl) {
    const cls = codeEl.className || "";
    const langMatch = cls.match(/language-([\w+-]+)/);
    if (!langMatch) return;
    const patterns = LANG_PATTERNS[langMatch[1]];
    if (!patterns || codeEl.dataset.highlighted) return;
    const source = codeEl.textContent;
    if (source.length > 20000) return;
    const combined = patterns.map(([, re]) => "(" + re.source + ")").join("|");
    const regex = new RegExp(combined, "g");
    let out = "";
    let last = 0;
    let match;
    while ((match = regex.exec(source)) !== null) {
      if (match[0] === "") {
        regex.lastIndex += 1;
        continue;
      }
      out += escapeHTML(source.slice(last, match.index));
      let clsName = "tok-kw";
      for (let g = 0; g < patterns.length; g += 1) {
        if (match[g + 1] !== undefined) {
          clsName = patterns[g][0];
          break;
        }
      }
      out += '<span class="' + clsName + '">' + escapeHTML(match[0]) + "</span>";
      last = match.index + match[0].length;
    }
    out += escapeHTML(source.slice(last));
    codeEl.innerHTML = out;
    codeEl.dataset.highlighted = "1";
  }

  $$("pre code").forEach(highlightCode);

  /* ---------------- TOC 滚动高亮 ---------------- */
  const tocLinks = $$(".toc-link");
  if (tocLinks.length) {
    const map = new Map();
    tocLinks.forEach((link) => {
      const id = decodeURIComponent(link.getAttribute("href").slice(1));
      const heading = document.getElementById(id);
      if (heading) map.set(heading, link);
    });
    let activeLink = null;
    const setActive = (link) => {
      if (link === activeLink) return;
      if (activeLink) activeLink.classList.remove("active");
      activeLink = link || null;
      if (activeLink) activeLink.classList.add("active");
    };
    const update = () => {
      const offset = 120;
      let current = null;
      for (const [heading, link] of map) {
        if (heading.getBoundingClientRect().top <= offset) current = link;
        else break;
      }
      setActive(current);
    };
    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  /* ---------------- 反馈 ---------------- */
  const feedback = $(".feedback");
  if (feedback) {
    const actions = $(".feedback-actions", feedback);
    $$(".feedback-btn", feedback).forEach((btn) => {
      btn.addEventListener("click", () => {
        $$(".feedback-btn", feedback).forEach((b) => b.classList.remove("pressed"));
        btn.classList.add("pressed");
        if (actions) {
          const thanks = document.createElement("span");
          thanks.className = "feedback-thanks";
          thanks.textContent = "感谢你的反馈，已记录在本地。";
          actions.replaceChildren(thanks);
        }
      });
    });
  }

  /* ---------------- 搜索 ---------------- */
  const dialog = $("#searchDialog");
  const input = $("#searchInput");
  const resultsEl = $("#searchResults");
  const searchBtn = $("#searchBtn");
  const drawerSearchBtn = $("#drawerSearchBtn");
  const searchClose = $("#searchClose");
  let indexPromise = null;
  let results = [];
  let selected = -1;

  function loadIndex() {
    if (!indexPromise) {
      indexPromise = fetch(BASE + "/search.json")
        .then((res) => res.json())
        .catch(() => []);
    }
    return indexPromise;
  }

  const escapeReg = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

  function markText(text, query) {
    if (!query) return escapeHTML(text);
    const re = new RegExp("(" + escapeReg(query) + ")", "ig");
    return escapeHTML(text).replace(re, "<mark>$1</mark>");
  }

  function renderResults(query, items) {
    if (!resultsEl || !input) return;
    resultsEl.innerHTML = "";
    results = [];
    selected = -1;

    if (!query.trim()) {
      const quick = items.slice(0, 9);
      const label = document.createElement("div");
      label.className = "search-group-label";
      label.textContent = "常用页面";
      resultsEl.appendChild(label);
      quick.forEach((item) => appendItem(item, ""));
      return;
    }

    const q = query.trim().toLowerCase();
    const scored = items
      .map((item) => {
        let score = 0;
        if (item.title.toLowerCase().includes(q)) score += 6;
        if (item.section.toLowerCase().includes(q)) score += 2;
        if ((item.headings || []).some((h) => h.toLowerCase().includes(q))) score += 3;
        if ((item.description || "").toLowerCase().includes(q)) score += 2;
        if ((item.text || "").toLowerCase().includes(q)) score += 1;
        return { item, score };
      })
      .filter((entry) => entry.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, 14)
      .map((entry) => entry.item);

    if (!scored.length) {
      const empty = document.createElement("div");
      empty.className = "search-empty";
      empty.textContent = "没有找到匹配的页面，试试其他关键词。";
      resultsEl.appendChild(empty);
      return;
    }

    scored.forEach((item) => appendItem(item, query.trim()));

    function appendItem(item, qText) {
      const idx = results.length;
      results.push(item.url);
      const a = document.createElement("a");
      a.className = "search-item";
      a.href = item.url;
      a.dataset.index = String(idx);
      const title = document.createElement("div");
      title.className = "search-item-title";
      title.innerHTML =
        markText(item.title, qText) +
        '<span class="search-item-meta">' + escapeHTML(item.section) + "</span>";
      const snippetText =
        (item.description && item.description.length > 8 ? item.description : item.text) || "";
      const snippet = document.createElement("div");
      snippet.className = "search-item-snippet";
      snippet.innerHTML = markText(snippetText.slice(0, 110), qText);
      a.appendChild(title);
      a.appendChild(snippet);
      a.addEventListener("mousemove", () => selectResult(idx));
      resultsEl.appendChild(a);
    }
  }

  function selectResult(idx) {
    if (!resultsEl) return;
    const nodes = $$(".search-item", resultsEl);
    if (!nodes.length) return;
    selected = Math.max(0, Math.min(idx, nodes.length - 1));
    nodes.forEach((node, i) => node.classList.toggle("selected", i === selected));
    const current = nodes[selected];
    if (current) current.scrollIntoView({ block: "nearest" });
  }

  function openSearch() {
    if (!dialog || !input) return;
    dialog.hidden = false;
    body.classList.add("no-scroll");
    input.value = "";
    input.focus();
    loadIndex().then((items) => renderResults("", items || []));
  }

  function closeSearch() {
    if (!dialog) return;
    dialog.hidden = true;
    body.classList.remove("no-scroll");
    if (searchBtn) searchBtn.focus({ preventScroll: true });
  }

  if (searchBtn) searchBtn.addEventListener("click", openSearch);
  if (drawerSearchBtn)
    drawerSearchBtn.addEventListener("click", () => {
      closeDrawer(false);
      openSearch();
    });
  if (searchClose) searchClose.addEventListener("click", closeSearch);
  if (dialog) {
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) closeSearch();
    });
  }
  if (input) {
    input.addEventListener("input", () => {
      loadIndex().then((items) => renderResults(input.value, items || []));
    });
    input.addEventListener("keydown", (event) => {
      if (event.key === "ArrowDown") {
        event.preventDefault();
        selectResult(selected + 1);
      } else if (event.key === "ArrowUp") {
        event.preventDefault();
        selectResult(selected - 1);
      } else if (event.key === "Enter") {
        const target = results.length ? (results[selected >= 0 ? selected : 0] || results[0]) : null;
        if (target) window.location.href = target;
      }
    });
  }

  document.addEventListener("keydown", (event) => {
    const isTyping =
      event.target instanceof HTMLElement &&
      (event.target.matches("input, textarea, select") || event.target.isContentEditable);
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      if (dialog && dialog.hidden) openSearch();
      else if (dialog) closeSearch();
      return;
    }
    if (event.key === "/" && !isTyping && !dialog?.hidden) {
      // 输入框中不拦截
    } else if (event.key === "/" && !isTyping) {
      const searchOpen = dialog && !dialog.hidden;
      if (!searchOpen) {
        event.preventDefault();
        openSearch();
      }
    }
    if (event.key === "Escape") {
      if (dialog && !dialog.hidden) closeSearch();
      else if (drawer && drawer.classList.contains("open")) closeDrawer();
    }
  });

  /* 首次访问提示搜索快捷键（仅在桌面端展示一次） */
  if (searchBtn && !localStorage.getItem("aistudio-docs-hint")) {
    try {
      localStorage.setItem("aistudio-docs-hint", "1");
    } catch (e) {}
  }
})();
