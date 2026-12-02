/**
 * MathJax configuration for the scalar-physics site.
 *
 * The bundle is self-hosted at assets/vendor/mathjax/tex-svg-full.js. Only
 * pymdownx.arithmatex output is processed, so raw text in the TOC, code
 * blocks, and search snippets is never silently treated as math.
 */
window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"]],
    displayMath: [["\\[", "\\]"]],
    processEscapes: true,
    processEnvironments: true
  },
  options: {
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex",
    enableAssistiveMml: true
  },
  svg: {
    fontCache: "global"
  }
};

(function () {
  var attempts = 0;

  function typeset() {
    if (!window.MathJax || !window.MathJax.startup) {
      if (attempts++ < 50) {
        window.setTimeout(typeset, 100);
      }
      return;
    }

    attempts = 0;
    window.MathJax.startup.promise
      .then(function () {
        if (MathJax.startup.output && MathJax.startup.output.clearCache) {
          MathJax.startup.output.clearCache();
        }
        if (MathJax.typesetClear) {
          MathJax.typesetClear();
        }
        if (MathJax.texReset) {
          MathJax.texReset();
        }
        return MathJax.typesetPromise();
      })
      .catch(function (error) {
        console.error("MathJax typeset failed", error);
      });
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(typeset);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", typeset);
  } else {
    typeset();
  }

  window.setTimeout(function () {
    if (window.MathJax && window.MathJax.startup) {
      return;
    }
    if (!document.querySelector(".arithmatex")) {
      return;
    }
    var target = document.querySelector(".md-content__inner") || document.body;
    var note = document.createElement("div");
    note.className = "mathjax-fallback";
    note.setAttribute("role", "status");
    note.textContent =
      "Equations could not be rendered because MathJax failed to load. " +
      "Check that JavaScript is enabled and the local MathJax asset is available.";
    target.prepend(note);
  }, 5000);
})();
