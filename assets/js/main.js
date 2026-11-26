/* Stofpad Skuur - small, dependency-free interactions */
(() => {
  const WA = "27818871038";
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const waLink = (text) => `https://wa.me/${WA}?text=${encodeURIComponent(text)}`;

  /* ---------- Header turns solid after the hero; mobile action bar appears ---------- */
  const head = $(".site-head");
  const bar = $(".action-bar");
  const sentinel = $(".top-sentinel");
  if (head && sentinel && !head.classList.contains("site-head--page")) {
    new IntersectionObserver(([e]) => {
      head.classList.toggle("is-solid", !e.isIntersecting);
      if (bar) {
        bar.classList.toggle("is-on", !e.isIntersecting);
        document.body.classList.toggle("has-bar", !e.isIntersecting);
      }
    }).observe(sentinel);
  }

  /* ---------- Mobile menu ---------- */
  const menu = $("#spyskaart");
  const openBtn = $(".site-head .menu-btn");
  if (menu && openBtn) {
    const setMenu = (open) => {
      menu.classList.toggle("is-open", open);
      openBtn.setAttribute("aria-expanded", String(open));
      document.documentElement.style.overflow = open ? "hidden" : "";
      if (open) $("[data-close]", menu).focus(); else openBtn.focus({ preventScroll: true });
    };
    openBtn.addEventListener("click", () => setMenu(true));
    $("[data-close]", menu).addEventListener("click", () => setMenu(false));
    $$("a", menu).forEach((a) => a.addEventListener("click", () => setMenu(false)));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && menu.classList.contains("is-open")) setMenu(false); });
  }

  /* ---------- Prefilled WhatsApp messages ---------- */
  const messages = {
    viewing: "Hallo Judy, ek wil graag ’n besigtiging by Stofpad Skuur bespreek.",
    hello: "Hallo Judy, ek het ’n vraag oor Stofpad Skuur.",
    elope: "Hallo Judy, ons stel belang in die elope-troue van R10 000 op 12 Desember 2026. Is daar nog plek?",
  };
  $$("[data-wa]").forEach((a) => {
    const kind = a.dataset.wa;
    if (messages[kind]) a.href = waLink(messages[kind]);
  });

  /* ---------- Occasions: hover (desktop) or tap (all) to reveal ---------- */
  const occItems = $$(".occ__item");
  const stageImgs = $$(".occ__stage img");
  const activate = (item) => {
    occItems.forEach((it) => {
      const on = it === item;
      it.classList.toggle("is-active", on);
      $(".occ__btn", it).setAttribute("aria-expanded", String(on));
    });
    const idx = Number(item.dataset.img);
    stageImgs.forEach((img, i) => img.classList.toggle("is-active", i === idx));
  };
  const canHover = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  occItems.forEach((item) => {
    const btn = $(".occ__btn", item);
    btn.addEventListener("click", () => activate(item));
    btn.addEventListener("focus", () => activate(item));
    if (canHover) item.addEventListener("mouseenter", () => activate(item));
  });
  // warm the stage images once the section is near
  const occSection = $("#geleenthede");
  if (occSection && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) { stageImgs.forEach((img) => { img.loading = "eager"; }); io.disconnect(); }
    }, { rootMargin: "600px" });
    io.observe(occSection);
  }

  /* ---------- Packages: year + guest count drive prices (from Judy's flyers) ---------- */
  const PRICES = {
    2026: {
      20: { silwer: 28600, goud: 32600, platinum: 35700 },
      30: { silwer: 30400, goud: 34400, platinum: 37500 },
      40: { silwer: 32900, goud: 36900, platinum: 39700 },
      50: { silwer: 35400, goud: 39400, platinum: 42200 },
      60: { silwer: 37900, goud: 40900, platinum: 44700 },
    },
    2027: {
      20: { silwer: 33800, goud: 37800, platinum: 40900 },
      30: { silwer: 36400, goud: 40400, platinum: 43500 },
      40: { silwer: 38900, goud: 42900, platinum: 45700 },
      50: { silwer: 41400, goud: 45400, platinum: 48200 },
      60: { silwer: 43900, goud: 46900, platinum: 50700 },
    },
  };
  const fmt = (n) => "R" + n.toLocaleString("en-ZA").replace(/[,  ]/g, " ");
  const state = { year: 2027, guests: 60 };
  const segs = $$("[data-seg]");
  const tween = (el, to) => {
    const from = Number(el.dataset.v || to);
    el.dataset.v = to;
    if (reduce || from === to) { el.textContent = fmt(to); return; }
    const t0 = performance.now(), dur = 520;
    const step = (t) => {
      const p = Math.min(1, (t - t0) / dur);
      const e = 1 - Math.pow(1 - p, 4);
      el.textContent = fmt(Math.round((from + (to - from) * e) / 100) * 100);
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const movePill = (seg) => {
    const pill = $(".seg__pill", seg);
    const btn = $('[aria-checked="true"]', seg);
    if (!pill || !btn || !btn.offsetWidth) return;
    pill.style.width = btn.offsetWidth + "px";
    pill.style.transform = `translateX(${btn.offsetLeft - 4}px)`;
  };
  const moveAllPills = () => segs.forEach(movePill);
  const render = () => {
    const { year, guests } = state;
    const table = PRICES[year][guests];
    Object.entries(table).forEach(([tier, val]) => {
      const el = $(`[data-price="${tier}"]`);
      if (el) tween(el, val);
    });
    $$("[data-guest-count]").forEach((el) => { el.textContent = guests; });
    $$("[data-year-label]").forEach((el) => { el.textContent = year; });
    const note = $("[data-year-note]");
    if (note) note.textContent = year === 2026
      ? "Pryse vir troues in 2026. Pryse kan verander; Judy bevestig alles in jou kwotasie."
      : "Pryse vir troues in 2027. Pryse kan verander; Judy bevestig alles in jou kwotasie.";
    $$('[data-wa="tier"]').forEach((a) => {
      const tier = a.dataset.tier;
      const price = fmt(table[tier.toLowerCase()]);
      a.href = waLink(`Hallo Judy, ek stel belang in die ${tier}-troupakket vir ${guests} gaste in ${year} (${price}). Watter datums is nog beskikbaar?`);
    });
  };
  const select = (seg, value, focus) => {
    const key = seg.dataset.seg === "year" ? "year" : "guests";
    state[key] = Number(value);
    $$("button", seg).forEach((b) => {
      const on = Number(b.dataset.value) === state[key];
      b.setAttribute("aria-checked", String(on));
      b.tabIndex = on ? 0 : -1;
      if (on && focus) b.focus();
    });
    movePill(seg);
    render();
  };
  if (segs.length) {
    $$("[data-price]").forEach((el) => { el.dataset.v = PRICES[state.year][state.guests][el.dataset.price]; });
    segs.forEach((seg) => {
      const btns = $$("button", seg);
      btns.forEach((b) => b.addEventListener("click", () => select(seg, b.dataset.value)));
      seg.addEventListener("keydown", (e) => {
        const vals = btns.map((b) => Number(b.dataset.value));
        const i = vals.indexOf(state[seg.dataset.seg === "year" ? "year" : "guests"]);
        if (e.key === "ArrowRight" || e.key === "ArrowDown") { e.preventDefault(); select(seg, vals[Math.min(vals.length - 1, i + 1)], true); }
        if (e.key === "ArrowLeft" || e.key === "ArrowUp") { e.preventDefault(); select(seg, vals[Math.max(0, i - 1)], true); }
      });
      const checked = $('[aria-checked="true"]', seg);
      select(seg, checked ? checked.dataset.value : btns[0].dataset.value);
    });
    window.addEventListener("resize", moveAllPills, { passive: true });
    document.fonts && document.fonts.ready.then(moveAllPills);
    // pills measure 0 while the section is far off-screen on some engines; re-measure when it arrives
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) moveAllPills(); }, { rootMargin: "200px" });
      io.observe($("#pakkette"));
    }
  }

  /* ---------- Package cards: swipe row on small screens, dots follow ---------- */
  const row = $(".cards");
  const dots = $$(".cards__dots button");
  if (row && dots.length) {
    const cardEls = $$(".card", row);
    const go = (i) => {
      const c = cardEls[i];
      row.scrollTo({ left: c.offsetLeft - (row.clientWidth - c.offsetWidth) / 2, behavior: reduce ? "auto" : "smooth" });
    };
    dots.forEach((d, i) => d.addEventListener("click", () => go(i)));
    let raf = 0;
    row.addEventListener("scroll", () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const mid = row.scrollLeft + row.clientWidth / 2;
        let best = 0, bestD = Infinity;
        cardEls.forEach((c, i) => {
          const d = Math.abs(c.offsetLeft + c.offsetWidth / 2 - mid);
          if (d < bestD) { bestD = d; best = i; }
        });
        dots.forEach((d, i) => d.classList.toggle("is-on", i === best));
      });
    }, { passive: true });
  }

  /* ---------- Gallery lightbox ---------- */
  const lb = $(".lightbox");
  const shots = $$(".masonry button");
  if (lb && shots.length) {
    const img = $("figure img", lb);
    const count = $(".lb-count", lb);
    let cur = 0;
    const show = (i) => {
      cur = (i + shots.length) % shots.length;
      const s = shots[cur];
      img.src = s.dataset.full;
      img.alt = $("img", s).alt;
      count.textContent = `${cur + 1} van ${shots.length}`;
    };
    shots.forEach((s, i) => s.addEventListener("click", () => { show(i); lb.showModal(); }));
    $(".lb-close", lb).addEventListener("click", () => lb.close());
    $(".lb-prev", lb).addEventListener("click", () => show(cur - 1));
    $(".lb-next", lb).addEventListener("click", () => show(cur + 1));
    lb.addEventListener("keydown", (e) => {
      if (e.key === "ArrowLeft") show(cur - 1);
      if (e.key === "ArrowRight") show(cur + 1);
    });
    lb.addEventListener("click", (e) => { if (e.target === lb || e.target.tagName === "FIGURE") lb.close(); });
    lb.addEventListener("close", () => shots[cur].focus({ preventScroll: true }));
    let x0 = null;
    lb.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }

  /* ---------- Map loads only when close to the viewport ---------- */
  const frame = $(".map iframe");
  if (frame) {
    const load = () => { frame.src = frame.dataset.src; };
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { load(); io.disconnect(); } }, { rootMargin: "400px" });
      io.observe(frame);
    } else load();
  }

  /* ---------- Enquiry form becomes a WhatsApp message ---------- */
  const form = $("#navraag");
  if (form) {
    const name = $("#f-naam", form);
    const err = $("#f-naam-err", form);
    const build = () => {
      const d = new FormData(form);
      const lines = [`Hallo Judy, my naam is ${String(d.get("naam")).trim()}.`, `Ek stel belang in ’n ${String(d.get("tipe")).toLowerCase()} by Stofpad Skuur.`];
      if (d.get("datum")) {
        const dt = new Date(d.get("datum") + "T12:00:00");
        lines.push(`Datum: ${dt.toLocaleDateString("af-ZA", { day: "numeric", month: "long", year: "numeric" })}`);
      }
      if (d.get("gaste")) lines.push(`Aantal gaste: ${d.get("gaste")}`);
      if (String(d.get("boodskap")).trim()) lines.push("", String(d.get("boodskap")).trim());
      return lines.join("\n");
    };
    const validate = () => {
      const ok = name.value.trim().length > 1;
      name.setAttribute("aria-invalid", String(!ok));
      err.textContent = ok ? "" : "Vul jou naam in sodat Judy weet met wie sy praat.";
      return ok;
    };
    name.addEventListener("blur", () => { if (name.value) validate(); });
    name.addEventListener("input", () => { if (name.getAttribute("aria-invalid") === "true") validate(); });
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      if (!validate()) { name.focus(); return; }
      window.open(waLink(build()), "_blank", "noopener");
    });
    const mail = $("#f-epos");
    mail.addEventListener("click", () => {
      if (!name.value.trim()) return;
      mail.href = `mailto:stofpadskuur@gmail.com?subject=${encodeURIComponent("Navraag oor Stofpad Skuur")}&body=${encodeURIComponent(build())}`;
    });
  }
})();
