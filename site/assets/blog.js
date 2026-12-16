/* WolfRealm — blog: barra de progresso de leitura e prefetch de links internos */
(function () {
  "use strict";

  /* ---------- barra de progresso de leitura ---------- */
  var article = document.querySelector(".b-body");
  if (article && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var bar = document.createElement("div");
    bar.className = "b-progress";
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);
    var update = function () {
      var rect = article.getBoundingClientRect();
      var total = rect.height - window.innerHeight;
      var pct = total > 0 ? Math.min(100, Math.max(0, (-rect.top / total) * 100)) : 0;
      bar.style.width = pct.toFixed(1) + "%";
    };
    update();
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update, { passive: true });
  }

  /* ---------- prefetch de links internos no hover/focus ---------- */
  var seen = {};
  var prefetch = function (href) {
    if (!href || seen[href]) return;
    if (!/^(\.{0,2}\/|\/)/.test(href)) return;
    if (href.indexOf("#") === 0) return;
    seen[href] = true;
    var link = document.createElement("link");
    link.rel = "prefetch";
    link.href = href;
    document.head.appendChild(link);
  };
  document.addEventListener(
    "mouseover",
    function (e) {
      var a = e.target.closest ? e.target.closest("a[href]") : null;
      if (a) prefetch(a.getAttribute("href"));
    },
    { passive: true }
  );
  document.addEventListener(
    "focusin",
    function (e) {
      var a = e.target.closest ? e.target.closest("a[href]") : null;
      if (a) prefetch(a.getAttribute("href"));
    },
    { passive: true }
  );
})();
