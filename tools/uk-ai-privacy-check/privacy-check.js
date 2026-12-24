/* ==========================================================================
 * FILE: tools/uk-ai-privacy-check/privacy-check.js
 * ==========================================================================
 *
 * PURPOSE:
 * Client-side scoring engine for the 60-second United Kingdom (UK) AI privacy
 * and sovereignty self-check. Zero network requests, cookies, or tracking.
 *
 * INVARIANTS:
 * 1. Updates DOM via textContent and createElement (never raw innerHTML).
 * 2. Every comment wraps at or below 80 columns in British English.
 * ========================================================================== */
(function () {
  "use strict";

  var SECTOR_NOTES = {
    legal:
      "Legal practices must safeguard Legal Professional Privilege under Bar " +
      "Standards Board (BSB) and Solicitors Regulation Authority (SRA) " +
      "duties alongside UK GDPR confidentiality rules.",
    finance:
      "Regulated brokers and wealth desks overseen by the Financial Conduct " +
      "Authority (FCA) need auditable trails, verbatim record retention, " +
      "and controls against Business Email Compromise (BEC).",
    medical:
      "Patient records constitute Special Category Data under UK GDPR and " +
      "must follow National Health Service (NHS) Caldicott Principles with " +
      "strict minimal exposure.",
    family:
      "Single-family offices and trustees handle multi-generational wealth, " +
      "deeds, and disbursements where third-party cloud exposure conflicts " +
      "with family discretion.",
    accountancy:
      "Accountants, tax advisers, and prime estate agents routinely hold " +
      "passports, bank statements, and Anti-Money Laundering (AML) records " +
      "requiring tight local access control.",
  };

  var QUESTION_ACTIONS = {
    q1: "Issue a plain-English policy banning confidential client text from " +
      "public cloud AI chat tools.",
    q2: "Map every AI vendor, data processor, and non-UK storage region " +
      "currently touching office files.",
    q3: "Move privileged or Special Category records onto air-gapped, " +
      "client-owned office hardware.",
    q4: "Require every automated briefing to keep the verbatim original " +
      "email and source citation attached.",
    q5: "Enable automated quarantine alerts for urgent bank-detail changes " +
      "and duplicate invoices before payment.",
    q6: "Consider purchasing a compact mini workstation directly in your " +
      "firm's name so you own the asset and index outright.",
  };

  var state = {
    q1: "unsure",
    q2: "unsure",
    q3: "unsure",
    q4: "unsure",
    q5: "unsure",
    q6: "no",
  };

  function $(id) {
    return document.getElementById(id);
  }

  function render() {
    var keys = ["q1", "q2", "q3", "q4", "q5", "q6"];
    var total = 0;
    var actions = [];

    keys.forEach(function (k) {
      if (state[k] === "yes") {
        total += 100 / 6;
      } else if (state[k] === "unsure") {
        total += 40 / 6;
        actions.push(QUESTION_ACTIONS[k]);
      } else {
        actions.push(QUESTION_ACTIONS[k]);
      }
    });

    var score = Math.round(total);
    var banner = $("risk-banner");
    banner.classList.remove(
      "risk-banner--low",
      "risk-banner--medium",
      "risk-banner--high"
    );

    if (score >= 78) {
      banner.classList.add("risk-banner--low");
      $("risk-label").textContent = "Strong Local Sovereignty";
    } else if (score >= 42) {
      banner.classList.add("risk-banner--medium");
      $("risk-label").textContent = "Moderate Cloud Exposure";
    } else {
      banner.classList.add("risk-banner--high");
      $("risk-label").textContent = "High Cloud Exposure";
    }

    $("risk-score").textContent = score + " / 100";
    var sector = $("sector-select").value || "legal";
    $("sector-note").textContent = SECTOR_NOTES[sector] || SECTOR_NOTES.legal;

    var list = $("risk-actions");
    while (list.firstChild) {
      list.removeChild(list.firstChild);
    }

    if (!actions.length) {
      var liDone = document.createElement("li");
      liDone.textContent =
        "Your stated controls reflect strong local sovereignty. Review " +
        "backup restores and user access quarterly.";
      list.appendChild(liDone);
      return;
    }

    actions.slice(0, 3).forEach(function (text) {
      var li = document.createElement("li");
      li.textContent = text;
      list.appendChild(li);
    });
  }

  function init() {
    var sector = $("sector-select");
    if (sector) {
      sector.addEventListener("change", render);
    }

    document.querySelectorAll("[data-q]").forEach(function (field) {
      var qKey = field.getAttribute("data-q");
      var buttons = field.querySelectorAll(".toggle-btn");
      buttons.forEach(function (btn) {
        btn.addEventListener("click", function () {
          state[qKey] = btn.getAttribute("data-val");
          buttons.forEach(function (b) {
            b.classList.toggle("is-selected", b === btn);
          });
          render();
        });
      });
    });

    var printBtn = $("print-risk-btn");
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
