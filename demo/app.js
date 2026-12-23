/**
 * ============================================================================
 * FILE: demo/app.js
 * ============================================================================
 *
 * PURPOSE:
 * Browser controller for the Heath & City email triage demonstration (/demo/).
 * Manages:
 * 1. Searchable 250-term practice dictionary with custom term additions.
 * 2. Ten read-only pre-classified office examples (instant switching, zero
 *    network requests, no action buttons).
 * 3. Dedicated "Try Your Own Email" live triage form sending POST
 *    /api/demo/triage with the left-panel blue flashing animation.
 *
 * WHAT THIS FILE IS NOT FOR:
 * - Contains zero credentials, internal model IDs, or personal records.
 * - Does not send emails or persist visitor text in cookies or localStorage.
 *
 * INVARIANTS:
 * 1. All untrusted response strings are inserted via textContent (never
 *    innerHTML) to eliminate cross-site scripting (XSS) risk.
 * 2. Every comment wraps at or below 80 columns in British English.
 * ============================================================================
 */

(function () {
  "use strict";

  const DATA = window.DEMO_DATA || {
    categories: [],
    glossary: [],
    scenarios: {},
    preloadedResults: {},
  };

  // Use local proxy on localhost/127.0.0.1, or the production endpoint.
  const IS_LOCAL =
    window.location.hostname === "localhost" ||
    window.location.hostname === "127.0.0.1";
  const API_URL = IS_LOCAL
    ? "/api/demo/triage"
    : "https://kay-classify.heathandcity.workers.dev/api/demo/triage";

  const state = {
    glossary: DATA.glossary.map((item) => Object.assign({}, item)),
    activeScenario: "legal",
    busy: false,
  };

  function $(id) {
    return document.getElementById(id);
  }

  /**
   * Render the dictionary filtered by search query and practice category.
   */
  function renderDictionary() {
    const listEl = $("dict-list");
    const query = ($("dict-search").value || "").trim().toLowerCase();
    const cat = $("dict-category").value || "";

    const filtered = state.glossary.filter((item) => {
      if (cat && item.category !== cat) return false;
      if (!query) return true;
      return (
        item.term.toLowerCase().includes(query) ||
        item.definition.toLowerCase().includes(query) ||
        item.category.toLowerCase().includes(query)
      );
    });

    listEl.textContent = "";
    if (filtered.length === 0) {
      const empty = document.createElement("p");
      empty.className = "demo-term-item__def";
      empty.textContent = "No dictionary terms match your current filter.";
      listEl.appendChild(empty);
    } else {
      const frag = document.createDocumentFragment();
      filtered.forEach((item) => {
        const card = document.createElement("div");
        card.className = "demo-term-item";
        card.setAttribute("role", "listitem");

        const top = document.createElement("div");
        top.className = "demo-term-item__top";

        const name = document.createElement("span");
        name.className = "demo-term-item__name";
        name.textContent = item.term;

        const catLabel = document.createElement("span");
        catLabel.className = "demo-term-item__cat";
        catLabel.textContent = item.category;

        top.appendChild(name);
        top.appendChild(catLabel);

        const def = document.createElement("p");
        def.className = "demo-term-item__def";
        def.textContent = item.definition;

        card.appendChild(top);
        card.appendChild(def);
        frag.appendChild(card);
      });
      listEl.appendChild(frag);
    }

    const total = state.glossary.length;
    $("dict-count-badge").textContent =
      filtered.length === total
        ? `${total} terms indexed`
        : `Showing ${filtered.length} of ${total} terms`;
    $("bridge-pill").textContent =
      `Active dictionary synchronised: ${total} terms indexed ` +
      `across ${DATA.categories.length} practice types`;
  }

  function fillList(ul, items, fallback) {
    ul.textContent = "";
    const entries = Array.isArray(items) && items.length > 0
      ? items
      : [fallback];
    entries.forEach((text) => {
      const li = document.createElement("li");
      li.textContent = String(text);
      ul.appendChild(li);
    });
  }

  /**
   * Render a normalised triage payload safely into either dashboard panel.
   *
   * @param {string} prefix - "res" for pre-classified, "custom" for live.
   * @param {object} data - response payload from data.js or live endpoint.
   * @param {boolean} isLive - true when returned from a live request.
   */
  function renderTriageInto(prefix, data, isLive) {
    const t = (data && data.triage) || {};
    const statusPill = $(`${prefix}-status-pill`);
    if (statusPill) {
      if (isLive) {
        const secs = (Number(data.latency_ms || 0) / 1000).toFixed(1);
        const total = Number(data.glossary_total || state.glossary.length);
        const matched = Number(data.glossary_matched || 0);
        statusPill.textContent =
          `Live · ${secs}s · ${matched}/${total} terms matched`;
        statusPill.classList.add("is-live");
      } else {
        statusPill.textContent = "Pre-classified example";
        statusPill.classList.remove("is-live");
      }
    }

    const priorityPill = $(`${prefix}-priority-pill`);
    const prio = (t.priority || "P1").toLowerCase();
    priorityPill.className = `demo-priority-pill demo-priority--${prio}`;
    priorityPill.textContent =
      `${t.priority || "P1"} · ${t.priority_label || "Today"}`;

    $(`${prefix}-bucket-name`).textContent =
      t.recommended_bucket_name || "General";
    $(`${prefix}-confidence`).textContent =
      `${Math.round(Number(t.confidence || 0) * 100)}%`;
    $(`${prefix}-rationale`).textContent = t.rationale || "";

    const barsEl = $(`${prefix}-bars`);
    barsEl.textContent = "";
    (t.category_scores || []).forEach((score) => {
      const pct = Math.round(Number(score.confidence || 0) * 100);
      const row = document.createElement("div");
      row.className = "demo-bar-row";

      const label = document.createElement("span");
      label.className = "demo-bar-label";
      label.textContent = score.name;

      const track = document.createElement("div");
      track.className = "demo-bar-track";

      const fill = document.createElement("div");
      fill.className = "demo-bar-fill";
      fill.style.width = `${pct}%`;
      track.appendChild(fill);

      const val = document.createElement("span");
      val.className = "demo-bar-pct";
      val.textContent = `${pct}%`;

      row.appendChild(label);
      row.appendChild(track);
      row.appendChild(val);
      barsEl.appendChild(row);
    });

    const d = t.extracted_details || {};
    $(`${prefix}-practice-pill`).textContent = d.practice_area || "General";
    $(`${prefix}-summary`).textContent = t.executive_summary || "";
    $(`${prefix}-party`).textContent = d.client_or_party || "Not stated";
    $(`${prefix}-reference`).textContent = d.reference || "Not stated";
    $(`${prefix}-value`).textContent = d.monetary_value || "Not stated";
    $(`${prefix}-deadline`).textContent = d.key_deadline || "Not stated";

    fillList(
      $(`${prefix}-flags`),
      t.risk_and_compliance_flags,
      "No urgent compliance or privilege flags detected."
    );
    fillList(
      $(`${prefix}-actions`),
      t.recommended_actions,
      "Review message and assign to the relevant team member."
    );

    const termsWrap = $(`${prefix}-terms`);
    termsWrap.textContent = "";
    const terms = Array.isArray(t.recognised_terms) ? t.recognised_terms : [];
    if (terms.length === 0) {
      const none = document.createElement("span");
      none.className = "demo-muted-copy";
      none.textContent = "No specialist dictionary terms matched.";
      termsWrap.appendChild(none);
    } else {
      terms.forEach((term) => {
        const chip = document.createElement("span");
        chip.className = "demo-term-chip";
        chip.textContent = term.term;
        if (term.definition) {
          chip.title = term.definition;
        }
        termsWrap.appendChild(chip);
      });
    }

    $(`${prefix}-reply`).textContent = t.suggested_reply || "";
  }

  /**
   * Load one read-only example and its matching pre-classified briefing.
   *
   * @param {string} key - scenario key matching the main page tiles.
   */
  function loadScenario(key) {
    const scenario = DATA.scenarios[key];
    const preloaded = DATA.preloadedResults[key];
    if (!scenario) return;

    state.activeScenario = key;
    $("preset-select").value = key;
    $("scenario-badge").textContent = scenario.category;
    $("email-from").value = scenario.sender;
    $("email-to").value = scenario.recipient;
    $("email-subject").value = scenario.subject;
    $("email-body").value = scenario.body;

    document.querySelectorAll(".demo-chip").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.preset === key);
    });

    if (preloaded) {
      renderTriageInto("res", preloaded, false);
    }
  }

  function setPanelView(prefix, attrName, view) {
    $(`${prefix}-card-routing`).hidden = view === "briefing";
    $(`${prefix}-card-briefing`).hidden = view === "routing";
    document.querySelectorAll(`[${attrName}]`).forEach((btn) => {
      btn.classList.toggle("active", btn.getAttribute(attrName) === view);
    });
  }

  function wireCopyButton(btnId, textId) {
    $(btnId).addEventListener("click", async () => {
      const text = $(textId).textContent || "";
      if (!text) return;
      try {
        await navigator.clipboard.writeText(text);
        $(btnId).textContent = "Copied";
        setTimeout(() => {
          $(btnId).textContent = "Copy draft";
        }, 1600);
      } catch (err) {
        $(btnId).textContent = "Copy failed";
      }
    });
  }

  /**
   * Submit the visitor's custom email to POST /api/demo/triage.
   * Displays the blue flashing animation strictly on the left intake panel.
   */
  async function runCustomAnalysis() {
    if (state.busy) return;
    const sender = ($("custom-from").value || "").trim();
    const recipient = ($("custom-to").value || "").trim();
    const subject = ($("custom-subject").value || "").trim();
    const body = ($("custom-body").value || "").trim();

    if (!body && !subject) {
      $("custom-error").textContent =
        "Please enter a subject or message body before analysing.";
      return;
    }

    state.busy = true;
    let succeeded = false;
    $("custom-error").textContent = "";
    $("custom-analyse-btn").disabled = true;
    $("custom-analyse-btn").classList.add("running");
    $("custom-intake-panel").classList.add("running");
    $("custom-status-pill").classList.remove("is-live");
    $("custom-status-pill").textContent = "Analysing";
    $("custom-spinner").hidden = false;
    $("custom-analyse-text").textContent = "Analysing";

    try {
      const resp = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email: { sender, recipient, subject, body },
          glossary: state.glossary,
        }),
      });
      const payload = await resp.json().catch(() => null);
      if (!resp.ok || !payload || !payload.ok || !payload.triage) {
        const msg = (payload && payload.error)
          ? payload.error
          : `Request failed (HTTP ${resp.status}).`;
        throw new Error(msg);
      }
      succeeded = true;
      $("custom-empty-state").hidden = true;
      $("custom-results-body").hidden = false;
      renderTriageInto("custom", payload, true);
    } catch (err) {
      $("custom-error").textContent =
        "Could not complete analysis: " +
        (err && err.message ? err.message : "unexpected error") +
        ". Please try again shortly.";
    } finally {
      state.busy = false;
      $("custom-analyse-btn").disabled = false;
      $("custom-analyse-btn").classList.remove("running");
      $("custom-intake-panel").classList.remove("running");
      if (!succeeded && $("custom-results-body").hidden) {
        $("custom-status-pill").textContent = "Ready";
      } else if (!succeeded) {
        $("custom-status-pill").textContent = "Previous result";
      }
      $("custom-spinner").hidden = true;
      $("custom-analyse-text").textContent = "Analyse Email";
    }
  }

  function init() {
    renderDictionary();
    loadScenario("legal");

    $("dict-search").addEventListener("input", renderDictionary);
    $("dict-category").addEventListener("change", renderDictionary);

    $("custom-term-form").addEventListener("submit", (event) => {
      event.preventDefault();
      const term = ($("custom-term-name").value || "").trim();
      const def = ($("custom-term-def").value || "").trim();
      if (!term || !def) return;
      state.glossary.unshift({
        term,
        category: "Custom",
        definition: def,
      });
      $("custom-term-name").value = "";
      $("custom-term-def").value = "";
      $("custom-term-status").textContent =
        `Added "${term}" — it will be applied when you analyse your own ` +
        "email below.";
      renderDictionary();
    });

    $("preset-select").addEventListener("change", (event) => {
      loadScenario(event.target.value);
    });

    document.querySelectorAll(".demo-chip").forEach((btn) => {
      btn.addEventListener("click", () => {
        loadScenario(btn.dataset.preset);
      });
    });

    document.querySelectorAll("[data-res-view]").forEach((btn) => {
      btn.addEventListener("click", () => {
        setPanelView("res", "data-res-view", btn.dataset.resView);
      });
    });

    document.querySelectorAll("[data-custom-view]").forEach((btn) => {
      btn.addEventListener("click", () => {
        setPanelView("custom", "data-custom-view", btn.dataset.customView);
      });
    });

    wireCopyButton("res-copy-reply-btn", "res-reply");
    wireCopyButton("custom-copy-reply-btn", "custom-reply");

    $("custom-clear-btn").addEventListener("click", () => {
      $("custom-from").value = "";
      $("custom-to").value = "";
      $("custom-subject").value = "";
      $("custom-body").value = "";
      $("custom-error").textContent = "";
    });

    $("custom-email-form").addEventListener("submit", (event) => {
      event.preventDefault();
      runCustomAnalysis();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
