// Theme showcase: the home page's living wall and the one-device reveal.
//
// Both read assets/showcase/packs.json (built by the rig's docs_showcase.py):
// packs newest release first, Planks last ("extra"), and the homepage looks.
// A page marks where they go:
//   <div class="bs-wall" data-assets="assets/"></div>      rows of e-reader screens drifting
//   <div class="bs-reveal" data-assets="assets/">...</div>  one e-reader, a chip per pack
// data-assets is the path to docs/assets/ from that page. Whatever is inside
// a mount stays until the list has loaded: without script, or offline, the
// page keeps its own stills.
//
// Motion (WCAG 2.2.2): the wall drifts only while the site's "Play videos
// automatically" switch is on (clips.js; it starts off for readers who ask
// for reduced motion). A mouse pointer resting on the hero pauses it; touch
// and scrolling never do. The reveal's wipe is skipped under reduced motion.
(function () {
  var KEY = "bs-autoplay";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var cache = {};                // packs.json URL > promise of the list

  function autoplayOn() {
    var v = null;
    try { v = window.localStorage.getItem(KEY); } catch (e) {}
    if (v === "on") return true;
    if (v === "off") return false;
    return !reduce.matches;
  }
  function syncMotion() {
    var still = !autoplayOn();
    document.querySelectorAll(".bs-wall").forEach(function (w) { w.classList.toggle("bs-still", still); });
  }
  // clips.js announces the switch; another tab changes it through storage.
  document.addEventListener("bs-autoplay", syncMotion);
  window.addEventListener("storage", function (e) { if (e.key === KEY) syncMotion(); });
  if (reduce.addEventListener) reduce.addEventListener("change", syncMotion);

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function load(base) {
    var url = new URL("showcase/packs.json", base).href;
    if (!cache[url]) {
      cache[url] = fetch(url, { credentials: "omit" }).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.json();
      });
      cache[url].catch(function () { delete cache[url]; });
    }
    return cache[url];
  }
  function baseOf(mount) {
    return new URL(mount.getAttribute("data-assets") || "assets/", window.location.href);
  }
  function img(base, path, cls) {
    var i = el("img", cls);
    i.src = new URL(path, base).href;
    i.alt = "";
    i.decoding = "async";
    return i;
  }

  // ---- the living wall ----
  function frame(base, path) {
    var f = el("div", "bs-frame");
    f.appendChild(img(base, path));
    return f;
  }
  function buildWall(mount, data) {
    var base = baseOf(mount);
    // Looks and packs taken in turn, so no row is all one kind.
    var looks = (data.looks || []).slice(), packs = [];
    (data.packs || []).forEach(function (p) {
      var s = p.small || {};
      var v = s.light || s.dark || s.grey;
      if (v) packs.push(v);
    });
    var all = [], li = 0, pi = 0;
    while (li < looks.length || pi < packs.length) {
      if (li < looks.length) all.push(looks[li++]);
      if (li < looks.length) all.push(looks[li++]);
      if (pi < packs.length) all.push(packs[pi++]);
    }
    if (!all.length) return;
    var rows = Math.max(1, Math.min(4, parseInt(mount.getAttribute("data-rows"), 10) || 3));
    // The middle row, the one most in view, carries every screen; the rows
    // around it take turns with the rest, from further along, so what passes
    // above or below also comes through the middle.
    var mid = Math.floor((rows - 1) / 2), others = rows - 1;
    var plane = el("div", "bs-plane");
    for (var r = 0; r < rows; r++) {
      var mine;
      if (r === mid) mine = all;
      else {
        var k = r < mid ? r : r - 1;
        var shift = Math.floor(all.length * (k + 1) / (others + 1));
        var turned = all.slice(shift).concat(all.slice(0, shift));
        mine = turned.filter(function (_x, i) { return i % others === k; });
      }
      var row = el("div", "bs-row" + (r % 2 ? " bs-rev" : ""));
      // The same pace on every row, whatever its length: about 5 s a screen.
      row.style.setProperty("--bs-dur", Math.round(mine.length * (5 + r * 0.6)) + "s");
      // Each row is its list twice: sliding by half loops without a seam.
      mine.concat(mine).forEach(function (path) { row.appendChild(frame(base, path)); });
      plane.appendChild(row);
    }
    mount.textContent = "";
    mount.setAttribute("aria-hidden", "true");
    mount.appendChild(plane);
    mount.classList.add("bs-ready");
    syncMotion();
    // No drifting while the hero is scrolled out of sight.
    if (window.IntersectionObserver) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) { mount.classList.toggle("bs-away", !e.isIntersecting); });
      }).observe(mount);
    }
  }

  // ---- the reveal ----
  function buildReveal(mount, data) {
    var base = baseOf(mount);
    var packs = (data.packs || []).filter(function (p) { return p && p.shots && (p.shots.light || p.shots.dark || p.shots.grey); });
    if (!packs.length) return;
    var box = el("div", "bs-reveal-box");
    var stage = el("div", "bs-stage");
    var bezel = el("div", "bs-bezel");
    var screen = el("div", "bs-screen");
    var under = img(base, packs[0].shots.light || packs[0].shots.dark || packs[0].shots.grey, "bs-shot");
    var grey = el("div", "bs-grey");
    var greyImg = el("img", "bs-shot"); greyImg.alt = ""; grey.appendChild(greyImg);
    var handle = el("div", "bs-handle");
    screen.appendChild(under); screen.appendChild(grey); screen.appendChild(handle);
    bezel.appendChild(screen);
    stage.appendChild(bezel);

    var side = el("div", "bs-reveal-side");
    var title = el("p", "bs-reveal-name");
    var line = el("p", "bs-reveal-line");
    var looks = el("div", "bs-looks");
    looks.setAttribute("role", "group");
    looks.setAttribute("aria-label", "Light or dark");
    var bLight = el("button", "bs-look", "Light"), bDark = el("button", "bs-look", "Dark");
    bLight.type = bDark.type = "button";
    looks.appendChild(bLight); looks.appendChild(bDark);
    var cmp = el("label", "bs-compare");
    var cmpText = el("span", null, "Colour / e-ink");
    var range = el("input");
    range.type = "range"; range.min = "0"; range.max = "100"; range.value = "100";
    range.setAttribute("aria-label", "Compare the colour screen with a black and white e-ink screen");
    cmp.appendChild(cmpText); cmp.appendChild(range);
    var chips = el("div", "bs-chips");
    chips.setAttribute("role", "group");
    chips.setAttribute("aria-label", "Theme packs");
    side.appendChild(chips); side.appendChild(title); side.appendChild(line);
    side.appendChild(looks); side.appendChild(cmp);
    box.appendChild(stage); box.appendChild(side);

    var cur = 0, look = "light";
    function shotOf(p, want) {
      var s = p.shots;
      if (want === "dark") return s.dark || s.light || s.grey;
      return s.light || s.dark || s.grey;
    }
    function setCompare() {
      var p = packs[cur];
      var on = !!(p.shots.grey && (p.shots.light || p.shots.dark));
      cmp.hidden = !on;
      grey.hidden = handle.hidden = !on;
      if (on) {
        greyImg.src = new URL(p.shots.grey, base).href;
        var v = Number(range.value);
        grey.style.clipPath = "inset(0 0 0 " + v + "%)";
        handle.style.left = v + "%";
        handle.hidden = v >= 100 || v <= 0;
      }
    }
    function show(i, first) {
      cur = i;
      var p = packs[i];
      chips.querySelectorAll(".bs-chip").forEach(function (c, j) {
        c.setAttribute("aria-pressed", j === i ? "true" : "false");
      });
      title.textContent = p.name;
      line.textContent = p.line || "";
      var hasL = !!p.shots.light, hasD = !!p.shots.dark;
      looks.hidden = !(hasL && hasD);
      if (!(hasL && hasD)) look = hasD ? "dark" : "light";
      bLight.setAttribute("aria-pressed", look === "light" ? "true" : "false");
      bDark.setAttribute("aria-pressed", look === "dark" ? "true" : "false");
      range.value = "100";
      var src = new URL(shotOf(p, look), base).href;
      if (first || reduce.matches) {
        screen.querySelectorAll(".bs-wipe").forEach(function (w) { w.remove(); });
        under.src = src;
        setCompare();
        return;
      }
      // Each tap opens its own circle over the screen, so a quick second tap
      // grows over the first while that one is still opening. A finished
      // wipe hands its picture to the screen underneath, then it and any
      // older wipe below it go.
      var w = el("div", "bs-wipe");
      var wi = el("img", "bs-shot"); wi.alt = ""; w.appendChild(wi);
      screen.insertBefore(w, grey);
      var started = false;
      var start = function () {
        if (started || !w.isConnected) return;
        started = true;
        void w.offsetWidth;
        w.classList.add("go");
        setTimeout(function () {
          if (!w.isConnected) return;          // a later wipe already finished over it
          under.src = src;
          var done = function () {
            if (!w.isConnected) return;
            var n = w;
            while (n) {
              var prev = n.previousElementSibling;
              if (n.classList && n.classList.contains("bs-wipe")) n.remove();
              n = prev;
            }
          };
          if (under.decode) under.decode().then(done, done); else done();
        }, 900);
      };
      wi.onload = start;
      wi.src = src;
      if (wi.complete && wi.naturalWidth) start();
      setCompare();
    }
    packs.forEach(function (p, i) {
      if (p.extra && i > 0) chips.appendChild(el("span", "bs-chip-gap"));
      var c = el("button", "bs-chip");
      c.type = "button";
      if (p.chip) c.appendChild(img(base, p.chip));
      c.appendChild(el("span", null, p.name));
      c.addEventListener("click", function () { show(i, false); });
      chips.appendChild(c);
    });
    function setLook(l) { if (look !== l) { look = l; show(cur, false); } }
    bLight.addEventListener("click", function () { setLook("light"); });
    bDark.addEventListener("click", function () { setLook("dark"); });
    range.addEventListener("input", setCompare);

    mount.textContent = "";
    mount.appendChild(box);
    mount.classList.add("bs-ready");
    show(0, true);
  }

  function setup() {
    syncMotion();
    document.querySelectorAll(".bs-wall:not(.bs-ready), .bs-reveal:not(.bs-ready)").forEach(function (m) {
      if (m.dataset.bsLoading) return;
      m.dataset.bsLoading = "1";
      load(baseOf(m)).then(function (data) {
        if (!data || data.version !== 1 || !document.body.contains(m)) return;
        if (m.classList.contains("bs-wall")) buildWall(m, data); else buildReveal(m, data);
      }).catch(function () { /* offline or missing: the page keeps what it had */ });
    });
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(setup);
  else document.addEventListener("DOMContentLoaded", setup);
})();
