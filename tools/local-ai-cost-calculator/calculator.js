/* ==========================================================================
 * FILE: tools/local-ai-cost-calculator/calculator.js
 * ==========================================================================
 *
 * PURPOSE:
 * Computes live 36-month Total Cost of Ownership (TCO) comparisons between
 * client-owned on-premises local AI, per-seat cloud AI subscriptions, and an
 * illustrative enterprise turnkey appliance. Zero network calls.
 *
 * INVARIANTS:
 * 1. Uses textContent for all output updates (never innerHTML).
 * 2. Every comment wraps at or below 80 columns in British English.
 * ========================================================================== */
(function () {
  "use strict";

  var MONTHS = 36;
  var ENTERPRISE_SETUP_GBP = 25000;
  var ENTERPRISE_MONTHLY_GBP = 1500;

  function $(id) {
    return document.getElementById(id);
  }

  function formatGbp(value) {
    return "\u00a3" + Math.round(value).toLocaleString("en-GB");
  }

  function update() {
    var seats = Number($("calc-seats").value) || 8;
    var cloudSeatMonthly = Number($("calc-cloud-fee").value) || 30;
    var consultancy = Number($("calc-consultancy").value) || 7500;
    var hardware = Number($("calc-hardware").value) || 3000;
    var localCareMonthly = Number($("calc-care").value) || 0;

    // 1. Update slider value readouts.
    $("calc-seats-val").textContent = seats + (seats === 1 ? " user" : " staff");
    $("calc-cloud-fee-val").textContent = formatGbp(cloudSeatMonthly) + " / mo";
    $("calc-consultancy-val").textContent = formatGbp(consultancy);
    $("calc-hardware-val").textContent = formatGbp(hardware);
    $("calc-care-val").textContent = formatGbp(localCareMonthly) + " / mo";

    // 2. Compute 36-month totals across the three options.
    var localUpfront = consultancy + hardware;
    var localTotal = localUpfront + localCareMonthly * MONTHS;
    var cloudMonthly = seats * cloudSeatMonthly;
    var cloudTotal = cloudMonthly * MONTHS;
    var entTotal = ENTERPRISE_SETUP_GBP + ENTERPRISE_MONTHLY_GBP * MONTHS;

    var maxTotal = Math.max(localTotal, cloudTotal, entTotal, 1);

    // 3. Render KPI figures and bar widths.
    $("out-local-total").textContent = formatGbp(localTotal);
    $("bar-local-label").textContent = formatGbp(localTotal);
    $("bar-cloud-label").textContent = formatGbp(cloudTotal);
    $("bar-ent-label").textContent = formatGbp(entTotal);

    $("bar-local").style.width = Math.max(4, (localTotal / maxTotal) * 100) + "%";
    $("bar-cloud").style.width = Math.max(4, (cloudTotal / maxTotal) * 100) + "%";
    $("bar-ent").style.width = Math.max(4, (entTotal / maxTotal) * 100) + "%";

    var diff = cloudTotal - localTotal;
    if (diff > 0) {
      $("out-delta").textContent = formatGbp(diff) + " saved";
    } else if (diff < 0) {
      $("out-delta").textContent = formatGbp(Math.abs(diff)) + " above cloud";
    } else {
      $("out-delta").textContent = "Break-even at 3 yrs";
    }

    // 4. Explain break-even timing clearly in plain British English.
    var monthlyAdvantage = cloudMonthly - localCareMonthly;
    var noteText = "";
    if (monthlyAdvantage > 0) {
      var monthsBreakEven = Math.ceil(localUpfront / monthlyAdvantage);
      noteText =
        "Cloud seats cost " +
        formatGbp(cloudMonthly) +
        "/month. Against " +
        formatGbp(localCareMonthly) +
        "/month optional local care, the owned workstation breaks even in " +
        monthsBreakEven +
        " months—while keeping 100% of records inside your office.";
    } else {
      noteText =
        "At this small headcount, cloud seats cost less per month on paper. " +
        "Many regulated offices still choose owned local hardware for zero " +
        "cloud exposure, custom email triage, and permanent asset ownership.";
    }
    noteText +=
      " Enterprise benchmark assumes " +
      formatGbp(ENTERPRISE_SETUP_GBP) +
      " setup + " +
      formatGbp(ENTERPRISE_MONTHLY_GBP) +
      "/month.";
    $("out-breakeven").textContent = noteText;
  }

  function init() {
    var ids = [
      "calc-seats",
      "calc-cloud-fee",
      "calc-consultancy",
      "calc-hardware",
      "calc-care",
    ];
    ids.forEach(function (id) {
      var el = $(id);
      if (el) {
        el.addEventListener("input", update);
      }
    });
    var printBtn = $("print-calc-btn");
    if (printBtn) {
      printBtn.addEventListener("click", function () {
        window.print();
      });
    }
    update();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
