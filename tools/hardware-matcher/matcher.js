/* ==========================================================================
 * FILE: tools/hardware-matcher/matcher.js
 * ==========================================================================
 *
 * PURPOSE:
 * Matches a small United Kingdom (UK) office with one of three practical,
 * client-owned local Artificial Intelligence (AI) workstation tiers based on
 * team size, main workload, and rough archive size. Zero network requests.
 *
 * INVARIANTS:
 * 1. Uses textContent / createElement for all DOM updates (never innerHTML).
 * 2. Every comment wraps at or below 80 columns in British English.
 * ========================================================================== */
(function () {
  "use strict";

  var TIERS = {
    compact: {
      name: "Compact Desk Node",
      budget: "\u00a31,800 \u2013 \u00a32,400",
      summary:
        "A neat, near-silent box for a solo principal or small team of up " +
        "to three people handling daily email sorting, reminders, and " +
        "everyday document lookups.",
      specs: [
        "Form factor: small desk-top unit about the size of a thick book.",
        "Memory & storage: 32\u201348 GB memory with 1 TB encrypted storage.",
        "Best fit: shared inbox sorting and crisp morning briefings.",
        "Ownership: bought directly in your company's name in the UK."
      ]
    },
    shared: {
      name: "Shared Office Workstation",
      budget: "\u00a32,800 \u2013 \u00a33,800",
      summary:
        "A clever, desk-friendly mini workstation sized comfortably for a " +
        "team of up to ten people sorting shared email and pulling answers " +
        "from years of invoices and PDFs.",
      specs: [
        "Form factor: compact mini workstation on a desk or shelf.",
        "Memory & storage: 64 GB memory with 2 TB encrypted storage.",
        "Best fit: whole-office admin, inbox triage, and archive search.",
        "Ownership: bought directly in your company's name in the UK."
      ]
    },
    heavy: {
      name: "Heavy Archive Workstation",
      budget: "\u00a34,500 \u2013 \u00a36,500",
      summary:
        "Extra memory and fast encrypted storage for larger offices, long " +
        "legal or medical bundles, voice transcription, and multi-year " +
        "document vaults.",
      specs: [
        "Form factor: low-noise tower or high-memory desktop workstation.",
        "Memory & storage: 96\u2013128 GB memory with 4 TB+ mirrored storage.",
        "Best fit: 11+ staff, large PDF bundles, and local dictation.",
        "Ownership: bought directly in your company's name in the UK."
      ]
    }
  };

  var state = {
    team: "office"
  };

  function $(id) {
    return document.getElementById(id);
  }

  function scoreTier() {
    var workloadEl = $("matcher-workload");
    var archiveEl = $("matcher-archive");
    var workload = workloadEl ? workloadEl.value : "docs";
    var archive = archiveEl ? archiveEl.value : "medium";

    var points = 0;
    if (state.team === "office") points += 1;
    if (state.team === "larger") points += 3;

    if (workload === "docs") points += 1;
    if (workload === "heavy") points += 2;

    if (archive === "medium") points += 1;
    if (archive === "large") points += 2;

    if (points <= 1) return TIERS.compact;
    if (points <= 3) return TIERS.shared;
    return TIERS.heavy;
  }

  function render() {
    var tier = scoreTier();
    $("out-tier-name").textContent = tier.name;
    $("out-tier-budget").textContent = tier.budget;
    $("out-tier-summary").textContent = tier.summary;

    var listEl = $("out-tier-specs");
    if (listEl) {
      while (listEl.firstChild) {
        listEl.removeChild(listEl.firstChild);
      }
      tier.specs.forEach(function (line) {
        var li = document.createElement("li");
        li.textContent = line;
        listEl.appendChild(li);
      });
    }
  }

  function init() {
    var buttons = document.querySelectorAll(".toggle-btn[data-group='team']");
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.team = btn.getAttribute("data-value") || "office";
        buttons.forEach(function (other) {
          other.classList.toggle("is-selected", other === btn);
        });
        render();
      });
    });

    ["matcher-workload", "matcher-archive"].forEach(function (id) {
      var el = $(id);
      if (el) {
        el.addEventListener("change", render);
      }
    });

    var printBtn = $("print-matcher-btn");
    if (printBtn) {
      printBtn.addEventListener("click", function () {
        window.print();
      });
    }

    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
