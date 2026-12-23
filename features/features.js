/* ==========================================================================
 * FILE: features/features.js
 * ==========================================================================
 *
 * PURPOSE:
 * Two small client-side jobs for the standalone /features/ catalogue:
 * 1. Reveal each capability section as it enters the viewport so its CSS
 *    vignette plays in view.
 * 2. Highlight the active entry in the sticky desktop index rail.
 *
 * WHAT THIS FILE IS NOT FOR:
 * - Zero network requests, analytics, cookies, or external dependencies.
 * - Under prefers-reduced-motion, CSS renders everything statically at full
 *   opacity, so revealing sections immediately is harmless.
 * ========================================================================== */
(function () {
  "use strict";

  function wireRevealAndRail() {
    var sections = Array.prototype.slice.call(
      document.querySelectorAll(".feat, .feat-coda")
    );
    var railLinks = Array.prototype.slice.call(
      document.querySelectorAll(".feat-rail a")
    );

    if (!sections.length) {
      return;
    }

    // Fallback for browsers without IntersectionObserver: show everything.
    if (typeof window.IntersectionObserver !== "function") {
      sections.forEach(function (section) {
        section.classList.add("is-revealed");
      });
      return;
    }

    // Step 1: Observe each section once and trigger its entrance animation.
    var revealObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-revealed");
            revealObserver.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.14, rootMargin: "0px 0px -6% 0px" }
    );

    sections.forEach(function (section) {
      revealObserver.observe(section);
    });

    if (!railLinks.length) {
      return;
    }

    // Step 2: Track whichever capability sits closest to the mid-viewport.
    var railObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) {
            return;
          }
          var id = entry.target.getAttribute("id");
          railLinks.forEach(function (link) {
            var isMatch = link.getAttribute("href") === "#" + id;
            link.classList.toggle("is-active", isMatch);
          });
        });
      },
      { rootMargin: "-40% 0px -40% 0px" }
    );

    sections.forEach(function (section) {
      if (section.getAttribute("id")) {
        railObserver.observe(section);
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", wireRevealAndRail);
  } else {
    wireRevealAndRail();
  }
})();
