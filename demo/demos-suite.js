/**
 * ============================================================================
 * FILE: demo/demos-suite.js
 * ============================================================================
 *
 * PURPOSE:
 * Interactive client-side controller for the 8-workflow /demo/ suite:
 * Workspace switcher (desktop rail + mobile selector + URL hash deep-links),
 * Stage 1 Email Triage sub-tabs, and 7 self-contained office demos (CRM,
 * Archive Q&A, Fraud Guardrails, FX Accounts, Thread Brief & Gaps, Voice Note
 * to Letter/Diary, and Guided Form Auto-Fill).
 *
 * WHAT THIS FILE IS NOT FOR:
 * - Does not transmit any data to external servers or modify demo/app.js.
 * - Does not use innerHTML with dynamic data (strictly safe DOM creation).
 *
 * INVARIANTS:
 * 1. Every comment wraps at or below 80 columns in British English.
 * 2. All stateful demos include a clean Reset button for repeatable playback.
 * 3. Respects prefers-reduced-motion: reduce for staggered/animated reveals.
 * ============================================================================
 */
(function () {
  "use strict";

  var DATA = window.DEMO_SUITE_DATA;
  if (!DATA) return;

  var REDUCED_MOTION =
    window.matchMedia &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // --------------------------------------------------------------------------
  // Shared Safe DOM & Clipboard Helpers
  // --------------------------------------------------------------------------
  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function clear(node) {
    while (node && node.firstChild) {
      node.removeChild(node.firstChild);
    }
  }

  function clone(obj) {
    return JSON.parse(JSON.stringify(obj));
  }

  function statusBar(text) {
    var bar = el("div", "suite-status-bar");
    bar.appendChild(
      el("span", "", text || "Running locally in browser \u00b7 0 bytes sent")
    );
    bar.appendChild(el("span", "", "Fictional London office dataset"));
    return bar;
  }

  function copyBtn(label, getText) {
    var b = el("button", "suite-btn", label || "Copy draft");
    b.type = "button";
    b.addEventListener("click", function () {
      var val = getText();
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(val).then(
          function () {
            b.textContent = "Copied \u2713";
            setTimeout(function () { b.textContent = label || "Copy draft"; }, 1800);
          },
          function () { b.textContent = "Copy unavailable"; }
        );
      }
    });
    return b;
  }

  function sealNote(text) {
    return el(
      "div",
      "suite-seal",
      text || "Draft only \u2014 nothing is ever sent automatically."
    );
  }

  // --------------------------------------------------------------------------
  // Workspace Router & Email Triage Sub-Tabs
  // --------------------------------------------------------------------------
  var WORKFLOW_IDS = DATA.workflows.map(function (w) { return w.id; });
  var currentWorkflow = "triage";
  var stopVoiceTimer = null;

  function initWorkspace() {
    var rail = document.getElementById("ws-rail");
    var mobSelect = document.getElementById("ws-mobile-select");
    var prevBtn = document.getElementById("ws-prev-btn");
    var nextBtn = document.getElementById("ws-next-btn");
    var countEl = document.getElementById("ws-mobile-count");
    var wsSection = document.getElementById("ws-section");
    if (!rail || !mobSelect) return;

    var tabButtons = [];
    DATA.workflows.forEach(function (wf, idx) {
      var btn = el("button", "ws-tab");
      btn.type = "button";
      btn.setAttribute("role", "tab");
      btn.setAttribute("data-ws-tab", wf.id);
      btn.setAttribute("aria-controls", "stage-" + wf.id);
      var top = el("span", "ws-tab__top");
      top.appendChild(el("span", "ws-tab__title", wf.shortTitle));
      top.appendChild(el("span", "ws-tab__num", wf.badge));
      btn.appendChild(top);
      btn.appendChild(el("span", "ws-tab__sub", wf.subtitle));
      btn.addEventListener("click", function () { selectWorkflow(wf.id, true, false); });
      btn.addEventListener("keydown", function (e) {
        var n = WORKFLOW_IDS.length;
        if (e.key === "ArrowRight") {
          e.preventDefault();
          var next = WORKFLOW_IDS[(idx + 1) % n];
          selectWorkflow(next, true, false);
          tabButtons[(idx + 1) % n].focus();
        } else if (e.key === "ArrowLeft") {
          e.preventDefault();
          var prev = WORKFLOW_IDS[(idx - 1 + n) % n];
          selectWorkflow(prev, true, false);
          tabButtons[(idx - 1 + n) % n].focus();
        }
      });
      rail.appendChild(btn);
      tabButtons.push(btn);

      var opt = el("option", "", wf.fullTitle);
      opt.value = wf.id;
      mobSelect.appendChild(opt);
    });

    function selectWorkflow(id, pushHash, scrollToStage) {
      if (WORKFLOW_IDS.indexOf(id) === -1) id = "triage";
      if (currentWorkflow === "voice" && id !== "voice" && stopVoiceTimer) {
        stopVoiceTimer();
      }
      currentWorkflow = id;
      var idx = WORKFLOW_IDS.indexOf(id);

      tabButtons.forEach(function (b) {
        var active = b.getAttribute("data-ws-tab") === id;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-selected", active ? "true" : "false");
        b.setAttribute("tabindex", active ? "0" : "-1");
      });

      WORKFLOW_IDS.forEach(function (wid) {
        var stage = document.getElementById("stage-" + wid);
        if (stage) stage.hidden = wid !== id;
      });

      mobSelect.value = id;
      if (countEl) {
        countEl.textContent = (idx + 1) + " of " + WORKFLOW_IDS.length;
      }
      if (prevBtn) prevBtn.disabled = idx === 0;
      if (nextBtn) nextBtn.disabled = idx === WORKFLOW_IDS.length - 1;

      if (pushHash && window.history && window.history.replaceState) {
        window.history.replaceState(null, "", "#" + id);
      }
      if (scrollToStage && wsSection && wsSection.scrollIntoView) {
        setTimeout(function () {
          wsSection.scrollIntoView({
            behavior: REDUCED_MOTION ? "auto" : "smooth",
            block: "start"
          });
        }, 40);
      }
    }

    mobSelect.addEventListener("change", function () {
      selectWorkflow(mobSelect.value, true, false);
    });
    if (prevBtn) {
      prevBtn.addEventListener("click", function () {
        var i = WORKFLOW_IDS.indexOf(currentWorkflow);
        if (i > 0) selectWorkflow(WORKFLOW_IDS[i - 1], true, false);
      });
    }
    if (nextBtn) {
      nextBtn.addEventListener("click", function () {
        var i = WORKFLOW_IDS.indexOf(currentWorkflow);
        if (i < WORKFLOW_IDS.length - 1) selectWorkflow(WORKFLOW_IDS[i + 1], true, false);
      });
    }
    window.addEventListener("hashchange", function () {
      var h = (window.location.hash || "").replace("#", "");
      if (WORKFLOW_IDS.indexOf(h) !== -1) selectWorkflow(h, false, true);
    });

    // Stage 1 Email Triage inner sub-tabs.
    var subBtns = document.querySelectorAll("[data-triage-pane]");
    function selectSubTab(paneId) {
      subBtns.forEach(function (b) {
        var active = b.getAttribute("data-triage-pane") === paneId;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-selected", active ? "true" : "false");
      });
      ["examples", "custom", "dict"].forEach(function (p) {
        var node = document.getElementById("triage-pane-" + p);
        if (node) node.hidden = p !== paneId;
      });
    }
    subBtns.forEach(function (b) {
      b.addEventListener("click", function () {
        selectSubTab(b.getAttribute("data-triage-pane"));
      });
    });
    document.querySelectorAll('a[href="#custom-triage"]').forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        selectWorkflow("triage", true, false);
        selectSubTab("custom");
      });
    });

    var initialHash = (window.location.hash || "").replace("#", "");
    var hasValidHash = WORKFLOW_IDS.indexOf(initialHash) !== -1;
    selectWorkflow(hasValidHash ? initialHash : "triage", false, hasValidHash);
    selectSubTab("examples");
  }

  // --------------------------------------------------------------------------
  // Workflow 2: Zero-Touch CRM
  // --------------------------------------------------------------------------
  function mountCrm() {
    var root = document.getElementById("stage-crm");
    if (!root) return;
    clear(root);
    root.appendChild(statusBar("Zero-Touch CRM \u00b7 Running locally \u00b7 0 bytes sent"));

    var contacts = clone(DATA.crm.contacts);
    var selectedId = contacts[0].id;
    var companyFilter = "";
    var searchText = "";
    var ingestIdx = 0;
    var lastBadges = [];
    var lastRaw = null;

    var grid = el("div", "suite-grid");
    var left = el("div", "suite-card");
    var right = el("div", "suite-card");
    grid.appendChild(left);
    grid.appendChild(right);
    root.appendChild(grid);

    var lHead = el("div", "suite-card__head");
    lHead.appendChild(el("h3", "", "Living Office Directory"));
    var ctrlRow = el("div", "suite-chips");
    var ingestBtn = el("button", "suite-btn suite-btn--primary", "");
    ingestBtn.type = "button";
    var resetBtn = el("button", "suite-btn", "Reset");
    resetBtn.type = "button";
    ctrlRow.appendChild(ingestBtn);
    ctrlRow.appendChild(resetBtn);
    left.appendChild(lHead);
    left.appendChild(ctrlRow);

    var search = el("input", "demo-input");
    search.type = "search";
    search.placeholder = "Filter contacts, firms, or matters...";
    search.setAttribute("aria-label", "Filter CRM directory");
    left.appendChild(search);

    var filterBar = el("div", "suite-chips");
    filterBar.style.marginTop = "0.7rem";
    left.appendChild(filterBar);

    var listBox = el("div", "suite-list");
    left.appendChild(listBox);

    function renderFilters() {
      clear(filterBar);
      var firms = [""];
      contacts.forEach(function (c) {
        if (firms.indexOf(c.company) === -1) firms.push(c.company);
      });
      firms.forEach(function (f) {
        var chip = el("button", "suite-chip", f || "All (" + contacts.length + ")");
        chip.type = "button";
        chip.classList.toggle("is-active", f === companyFilter);
        chip.addEventListener("click", function () {
          companyFilter = f;
          renderFilters();
          renderList();
        });
        filterBar.appendChild(chip);
      });
    }

    function renderList() {
      clear(listBox);
      var q = searchText.toLowerCase();
      contacts.forEach(function (c) {
        if (companyFilter && c.company !== companyFilter) return;
        var hay = (c.name + " " + c.company + " " + c.role + " " + c.matter).toLowerCase();
        if (q && hay.indexOf(q) === -1) return;
        var btn = el("button", "suite-item");
        btn.type = "button";
        btn.classList.toggle("is-active", c.id === selectedId);
        btn.appendChild(el("div", "", c.name + " \u2014 " + c.role)).style.fontWeight = "800";
        btn.appendChild(
          el("div", "demo-muted-copy", c.company + " \u00b7 " + c.matter)
        ).style.fontSize = "0.84rem";
        btn.addEventListener("click", function () {
          selectedId = c.id;
          renderList();
          renderProfile();
        });
        listBox.appendChild(btn);
      });
    }

    function renderProfile() {
      clear(right);
      var c = contacts.filter(function (x) { return x.id === selectedId; })[0] || contacts[0];
      var head = el("div", "suite-card__head");
      var hWrap = el("div", "");
      hWrap.appendChild(el("h3", "", c.name));
      hWrap.appendChild(el("div", "demo-muted-copy", c.role + " \u00b7 " + c.company)).style.fontSize = "0.88rem";
      head.appendChild(hWrap);
      head.appendChild(el("span", "suite-pill suite-pill--gold", c.matter));
      right.appendChild(head);

      if (lastRaw && lastRaw.targetId === c.id && lastBadges.length) {
        var diff = el("div", "crm-diff-box");
        diff.appendChild(el("div", "demo-small-label", "Auto-extracted from incoming email"));
        var dList = el("div", "crm-diff-list");
        lastBadges.forEach(function (b) {
          dList.appendChild(el("div", "crm-diff-row", b));
        });
        diff.appendChild(dList);
        right.appendChild(diff);

        var pre = el("div", "crm-raw-preview");
        pre.style.marginTop = "0";
        pre.style.marginBottom = "0.95rem";
        pre.textContent =
          "SIMULATED INCOMING EMAIL\nFrom: " + lastRaw.rawFrom +
          "\nCc: " + lastRaw.rawCc +
          "\nSubject: " + lastRaw.rawSubject + "\n\n" +
          lastRaw.rawBody + "\n\n" + lastRaw.rawQuoted;
        right.appendChild(pre);
      }

      var kv = el("div", "crm-kv");
      [
        ["Email", c.email],
        ["Direct Dial", c.phone + (c.mobile ? " / " + c.mobile : "")],
        ["Value / Retainer", c.retainer],
        ["Renewal", c.renewal]
      ].forEach(function (pair) {
        var box = el("div", "crm-kv__box");
        box.appendChild(el("span", "crm-kv__label", pair[0]));
        box.appendChild(el("span", "crm-kv__val", pair[1]));
        kv.appendChild(box);
      });
      right.appendChild(kv);

      right.appendChild(el("div", "demo-small-label", "Linked Contacts & Triggers"));
      var trigList = el("div", "suite-chips");
      trigList.style.marginTop = "0.35rem";
      c.linked.forEach(function (l) { trigList.appendChild(el("span", "suite-pill suite-pill--ok", l)); });
      c.triggers.forEach(function (t) { trigList.appendChild(el("span", "suite-pill suite-pill--warn", t)); });
      right.appendChild(trigList);

      right.appendChild(el("div", "demo-small-label", "Open Actions (tick to complete)"));
      var actWrap = el("div", "suite-list");
      actWrap.style.margin = "0.4rem 0 0.85rem 0";
      c.actions.forEach(function (a) {
        var row = el("label", "guard-check-row");
        var chk = document.createElement("input");
        chk.type = "checkbox";
        chk.checked = !!a.done;
        var span = el("span", "", a.text + " (" + a.due + ")");
        if (a.done) span.style.textDecoration = "line-through";
        chk.addEventListener("change", function () {
          a.done = chk.checked;
          span.style.textDecoration = chk.checked ? "line-through" : "none";
        });
        var leftG = el("span", "");
        leftG.style.display = "flex";
        leftG.style.gap = "0.5rem";
        leftG.style.alignItems = "flex-start";
        leftG.appendChild(chk);
        leftG.appendChild(span);
        row.appendChild(leftG);
        actWrap.appendChild(row);
      });
      right.appendChild(actWrap);

      right.appendChild(el("div", "demo-small-label", "Auto-Extracted Timeline"));
      var tl = el("div", "suite-list");
      tl.style.marginTop = "0.4rem";
      c.timeline.forEach(function (t) {
        var item = el("div", "guard-check-row");
        item.appendChild(el("span", "suite-pill suite-pill--gold", t.date));
        item.appendChild(el("span", "", t.note));
        tl.appendChild(item);
      });
      right.appendChild(tl);
    }

    function updateIngestBtn() {
      if (ingestIdx < DATA.crm.ingests.length) {
        ingestBtn.disabled = false;
        ingestBtn.textContent =
          "Simulate incoming email (" + (ingestIdx + 1) + " of " + DATA.crm.ingests.length + ")";
      } else {
        ingestBtn.disabled = true;
        ingestBtn.textContent = "All sample emails simulated";
      }
    }

    ingestBtn.addEventListener("click", function () {
      var ing = DATA.crm.ingests[ingestIdx];
      if (!ing) return;
      var target = contacts.filter(function (c) { return c.id === ing.targetId; })[0];
      if (target) {
        if (ing.updates.mobile) target.mobile = ing.updates.mobile;
        if (ing.updates.retainer) target.retainer = ing.updates.retainer;
        if (ing.updates.addLinked) target.linked.push(ing.updates.addLinked);
        if (ing.updates.addTrigger) target.triggers.unshift(ing.updates.addTrigger);
        if (ing.updates.addAction) target.actions.unshift(clone(ing.updates.addAction));
        if (ing.updates.addTimeline) target.timeline.unshift(clone(ing.updates.addTimeline));
        selectedId = target.id;
      }
      lastBadges = ing.updates.badges.slice();
      lastRaw = ing;
      ingestIdx += 1;
      updateIngestBtn();
      renderList();
      renderProfile();
    });

    resetBtn.addEventListener("click", function () {
      contacts = clone(DATA.crm.contacts);
      selectedId = contacts[0].id;
      companyFilter = "";
      searchText = "";
      search.value = "";
      ingestIdx = 0;
      lastBadges = [];
      lastRaw = null;
      updateIngestBtn();
      renderFilters();
      renderList();
      renderProfile();
    });

    search.addEventListener("input", function () {
      searchText = search.value;
      renderList();
    });

    updateIngestBtn();
    renderFilters();
    renderList();
    renderProfile();
  }

  // --------------------------------------------------------------------------
  // Workflow 3: Ask Your Archive (Cited Q&A & Honest Refusal)
  // --------------------------------------------------------------------------
  function mountArchive() {
    var root = document.getElementById("stage-archive");
    if (!root) return;
    clear(root);
    root.appendChild(statusBar("5 local documents indexed \u00b7 0 bytes uploaded"));

    var grid = el("div", "suite-grid");
    var left = el("div", "suite-card");
    var right = el("div", "suite-card");
    grid.appendChild(left);
    grid.appendChild(right);
    root.appendChild(grid);

    var lHead = el("div", "suite-card__head");
    lHead.appendChild(el("h3", "", "Ask Your Private Archive"));
    lHead.appendChild(el("span", "suite-pill suite-pill--ok", "Exact Citations"));
    left.appendChild(lHead);

    var form = el("form", "");
    form.style.display = "flex";
    form.style.gap = "0.5rem";
    form.style.flexWrap = "wrap";
    var qInput = el("input", "demo-input");
    qInput.type = "search";
    qInput.style.flex = "1 1 220px";
    qInput.placeholder = "Ask about deadlines, cover, policies, or invoices...";
    qInput.setAttribute("aria-label", "Search local office archive");
    var askBtn = el("button", "suite-btn suite-btn--primary", "Ask");
    askBtn.type = "submit";
    form.appendChild(qInput);
    form.appendChild(askBtn);
    left.appendChild(form);

    var chipRow = el("div", "suite-chips");
    chipRow.style.marginTop = "0.85rem";
    left.appendChild(chipRow);

    var ansBox = el("div", "suite-pre");
    left.appendChild(ansBox);

    var citeRow = el("div", "suite-chips");
    left.appendChild(citeRow);

    var activeDocId = "doc1";

    function renderDoc() {
      clear(right);
      var doc = DATA.archive.docs.filter(function (d) { return d.id === activeDocId; })[0];
      if (!doc) return;
      var head = el("div", "suite-card__head");
      var wrap = el("div", "");
      wrap.appendChild(el("h3", "", doc.filename));
      wrap.appendChild(el("div", "demo-muted-copy", doc.meta)).style.fontSize = "0.82rem";
      head.appendChild(wrap);
      head.appendChild(el("span", "suite-pill suite-pill--gold", doc.refLabel));
      right.appendChild(head);

      var viewer = el("div", "");
      viewer.appendChild(el("p", "demo-muted-copy", doc.before)).style.fontSize = "0.9rem";
      viewer.appendChild(el("mark", "doc-highlight", doc.highlight));
      viewer.appendChild(el("p", "demo-muted-copy", doc.after)).style.fontSize = "0.9rem";
      right.appendChild(viewer);
      right.appendChild(sealNote("Verbatim excerpt displayed locally from your office vault."));
    }

    function renderNoDoc(queryText) {
      clear(right);
      var head = el("div", "suite-card__head");
      head.appendChild(el("h3", "", "Source Document Viewer"));
      head.appendChild(el("span", "suite-pill suite-pill--warn", "No match"));
      right.appendChild(head);
      var empty = el("div", "demo-empty-state");
      empty.appendChild(el("div", "demo-empty-state__title", "No matching source document"));
      empty.appendChild(
        el(
          "p",
          "",
          "Nothing in the 5 indexed local files supports \"" +
            (queryText || "").trim() +
            "\". The archive stays blank rather than citing an unrelated file."
        )
      );
      right.appendChild(empty);
    }

    function showResult(promptObj) {
      qInput.value = promptObj.query;
      ansBox.textContent = promptObj.answer;
      ansBox.style.borderLeft = promptObj.found
        ? "4px solid #115e59"
        : "4px solid #b45309";
      clear(citeRow);
      if (promptObj.citations && promptObj.citations.length) {
        promptObj.citations.forEach(function (cid) {
          var doc = DATA.archive.docs.filter(function (d) { return d.id === cid; })[0];
          if (!doc) return;
          var cb = el("button", "suite-btn suite-btn--teal", "Open " + doc.refLabel);
          cb.type = "button";
          cb.addEventListener("click", function () {
            activeDocId = doc.id;
            renderDoc();
          });
          citeRow.appendChild(cb);
        });
        activeDocId = promptObj.citations[0];
        renderDoc();
      } else {
        citeRow.appendChild(
          el("span", "suite-pill suite-pill--warn", "Zero matching sources \u2014 no guess made")
        );
        renderNoDoc(promptObj.query);
      }
    }

    DATA.archive.prompts.forEach(function (p) {
      var b = el("button", "suite-chip", p.label);
      b.type = "button";
      b.addEventListener("click", function () { showResult(p); });
      chipRow.appendChild(b);
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var rawQ = (qInput.value || "").trim();
      var q = rawQ.toLowerCase();
      if (!q) return;
      var best = null;
      var bestScore = 0;
      DATA.archive.prompts.forEach(function (p) {
        var score = 0;
        p.keywords.forEach(function (kw) {
          if (q.indexOf(kw) !== -1) score += 1;
        });
        if (score > bestScore) {
          bestScore = score;
          best = p;
        }
      });
      if (best && bestScore > 0) {
        showResult(best);
        return;
      }
      // Fallback: tokenised full-text search across the 5 indexed documents.
      var tokens = q.split(/[^a-z0-9\u00a3,.]+/).filter(function (t) {
        return t.length >= 3 && ["the", "and", "for", "with", "about", "what", "are", "have", "our", "from"].indexOf(t) === -1;
      });
      var matchedDocs = [];
      DATA.archive.docs.forEach(function (doc) {
        var hay = (
          doc.filename + " " + doc.meta + " " + doc.refLabel + " " +
          doc.before + " " + doc.highlight + " " + doc.after
        ).toLowerCase();
        var hits = 0;
        tokens.forEach(function (tok) {
          if (hay.indexOf(tok) !== -1) hits += 1;
        });
        if (hits > 0) matchedDocs.push({ doc: doc, hits: hits });
      });
      matchedDocs.sort(function (a, b) { return b.hits - a.hits; });
      if (matchedDocs.length > 0) {
        var topDoc = matchedDocs[0].doc;
        showResult({
          query: rawQ,
          found: true,
          answer:
            "Found a direct text match in " + topDoc.filename + " (" +
            topDoc.refLabel + "). Open the cited excerpt on the right to " +
            "verify the exact clause and figures.",
          citations: matchedDocs.slice(0, 2).map(function (m) { return m.doc.id; })
        });
      } else {
        showResult({
          query: rawQ,
          found: false,
          answer:
            "No supporting record found in your 5 indexed documents for \"" +
            rawQ +
            "\". Try asking about Meridian notice deadlines, bank-change " +
            "policy, Belsize Gallery transit cover, rent, or Caledonian NOK.",
          citations: []
        });
      }
    });

    showResult(DATA.archive.prompts[0]);
  }

  // --------------------------------------------------------------------------
  // Workflow 4: Payment Fraud & Compliance Guardrails
  // --------------------------------------------------------------------------
  function mountGuardrails() {
    var root = document.getElementById("stage-guardrails");
    if (!root) return;
    clear(root);
    root.appendChild(statusBar("Deterministic rules + local AI guardrails \u00b7 Edit fields live"));

    var grid = el("div", "suite-grid");
    var left = el("div", "suite-card");
    var right = el("div", "suite-card");
    grid.appendChild(left);
    grid.appendChild(right);
    root.appendChild(grid);

    var lHead = el("div", "suite-card__head");
    lHead.appendChild(el("h3", "", "Message Inspector"));
    var dirPill = el("span", "suite-pill suite-pill--gold", "Inbound");
    lHead.appendChild(dirPill);
    left.appendChild(lHead);

    var scenRow = el("div", "suite-chips");
    left.appendChild(scenRow);

    function makeField(id, label, value, isArea) {
      var wrap = el("div", "demo-field");
      var lbl = el("label", "demo-label", label);
      lbl.setAttribute("for", id);
      wrap.appendChild(lbl);
      var input = el(isArea ? "textarea" : "input", isArea ? "demo-textarea" : "demo-input");
      input.id = id;
      if (!isArea) input.type = "text";
      else input.rows = 3;
      input.value = value || "";
      wrap.appendChild(input);
      left.appendChild(wrap);
      return { wrap: wrap, input: input };
    }

    var fFromObj = makeField("guard-from", "From", "", false);
    var fReplyObj = makeField("guard-reply", "Reply-To", "", false);
    var fToObj = makeField("guard-to", "To", "", false);
    var fBankObj = makeField("guard-bank", "Sort Code / Account", "", false);
    var fAttObj = makeField("guard-att", "Attachment", "", false);
    var fBodyObj = makeField("guard-body", "Message Body", "", true);
    var fFrom = fFromObj.input;
    var fReply = fReplyObj.input;
    var fTo = fToObj.input;
    var fBank = fBankObj.input;
    var fAtt = fAttObj.input;
    var fBody = fBodyObj.input;

    var btnRow = el("div", "suite-chips");
    var checkBtn = el("button", "suite-btn suite-btn--primary", "Inspect Message");
    checkBtn.type = "button";
    var restoreBtn = el("button", "suite-btn", "Restore original");
    restoreBtn.type = "button";
    btnRow.appendChild(checkBtn);
    btnRow.appendChild(restoreBtn);
    left.appendChild(btnRow);

    var activeScen = DATA.guardrails.scenarios[0];

    function domainOf(addr) {
      var m = (addr || "").toLowerCase().match(/@([^>\s]+)/);
      return m ? m[1] : "";
    }

    function evaluate() {
      clear(right);
      var fromD = domainOf(fFrom.value);
      var replyD = domainOf(fReply.value);
      var toD = domainOf(fTo.value);
      var bodyLow = fBody.value.toLowerCase();
      var att = fAtt.value || "";
      var bank = fBank.value.trim();

      var risk = 8;
      var checks = [];
      var hasPaymentFlag = false;
      var hasLeakFlag = false;

      // 1. Lookalike domain check against verified vendor master.
      var masterMatch = DATA.guardrails.verifiedMaster[fromD];
      if (fromD.indexOf("caledonian-northsea-") !== -1 && fromD !== "caledonian-northsea.example") {
        risk += 38;
        hasPaymentFlag = true;
        checks.push(["FAIL", "Lookalike sender domain (" + fromD + " vs verified caledonian-northsea.example)"]);
      } else if (masterMatch) {
        checks.push(["PASS", "Sender domain matches verified vendor master (" + fromD + ")"]);
      } else {
        checks.push(["PASS", "No spoofing match on sender domain (" + (fromD || "local") + ")"]);
      }

      // 2. Reply-To mismatch.
      if (replyD && fromD && replyD !== fromD) {
        risk += 22;
        hasPaymentFlag = true;
        checks.push(["FAIL", "Reply-To mismatch (" + replyD + " differs from From)"]);
      } else {
        checks.push(["PASS", "From and Reply-To domains match"]);
      }

      // 3. Stored bank-detail verification.
      if (bank) {
        if (bank.indexOf("00-00-14") !== -1 && bank.indexOf("00004821") !== -1) {
          checks.push(["PASS", "Bank details match verified vendor record since 2023"]);
        } else if (bank.indexOf("00-00-31") !== -1 && bank.indexOf("00007712") !== -1) {
          checks.push(["PASS", "Bank details match verified supplier record since 2021"]);
        } else {
          risk += 26;
          hasPaymentFlag = true;
          checks.push(["FAIL", "Bank details differ from stored verified vendor master"]);
        }
      }

      // 4. BEC urgency / secrecy coercion cues.
      if (/unreachable|discreetly|before 15:00|urgent/.test(bodyLow)) {
        risk += 14;
        checks.push(["FAIL", "Coercion / urgency cues detected (deadline + call avoidance)"]);
      } else {
        checks.push(["PASS", "Routine tone with no secrecy or urgency coercion"]);
      }

      // 5. Outbound draft / external recipient data-leak guardrail.
      if (/draft|shareholder/i.test(att) && toD && toD.indexOf("meridian-holdings") === -1) {
        risk += 68;
        hasLeakFlag = true;
        checks.push(["FAIL", "Confidential DRAFT attachment addressed to unverified domain (" + toD + ")"]);
      }

      risk = Math.min(98, risk);
      var verdict = risk >= 75 ? "QUARANTINED" : risk >= 45 ? "HELD FOR REVIEW" : "CLEARED";
      var cls = risk >= 75 ? "bad" : risk >= 45 ? "warn" : "ok";

      var meter = el("div", "guard-score guard-score--" + cls);
      meter.appendChild(el("span", "", verdict));
      meter.appendChild(el("span", "", "Risk Score: " + risk + " / 100"));
      right.appendChild(meter);

      var list = el("div", "suite-list");
      checks.forEach(function (c) {
        var row = el("div", "guard-check-row");
        var pCls = c[0] === "FAIL" ? "bad" : "ok";
        row.appendChild(el("span", "suite-pill suite-pill--" + pCls, c[0]));
        row.appendChild(el("span", "", c[1]));
        list.appendChild(row);
      });
      right.appendChild(list);

      if (hasPaymentFlag && risk >= 75) {
        var cb = el("div", "crm-diff-box");
        cb.style.marginTop = "0.95rem";
        cb.appendChild(el("div", "demo-small-label", "Mandatory Verified Call-Back"));
        cb.appendChild(
          el(
            "p",
            "demo-muted-copy",
            "Do NOT dial any number inside the email. Under Partners' Minute " +
              "Item 4.2 (>£5,000), confirm verbally via Alastair Kerr's " +
              "pre-recorded directory line: 020 7946 0419."
          )
        );
        right.appendChild(cb);
      } else if (hasLeakFlag) {
        var lb = el("div", "crm-diff-box");
        lb.style.marginTop = "0.95rem";
        lb.appendChild(el("div", "demo-small-label", "Outbound Data-Leak Hold"));
        lb.appendChild(
          el(
            "p",
            "demo-muted-copy",
            "This draft has been held before leaving the office. Confirm " +
              "that the external recipient is authorised for Meridian Holdings " +
              "shareholder records, or replace the DRAFT spreadsheet with a " +
              "redacted approved summary."
          )
        );
        right.appendChild(lb);
      }
      right.appendChild(sealNote("Edit any field on the left and click Inspect Message to test live."));
    }

    function loadScenario(sc) {
      activeScen = sc;
      dirPill.textContent = sc.direction || "Inbound";
      fFrom.value = sc.from;
      fReply.value = sc.replyTo;
      fTo.value = sc.to;
      var hasBank = !!sc.sortCode;
      fBank.value = hasBank ? sc.sortCode + " / " + sc.account : "";
      fBankObj.wrap.hidden = !hasBank;
      fAtt.value = sc.attachment;
      fBody.value = sc.body;
      Array.prototype.forEach.call(scenRow.children, function (c, i) {
        c.classList.toggle("is-active", DATA.guardrails.scenarios[i].id === sc.id);
      });
      evaluate();
    }

    DATA.guardrails.scenarios.forEach(function (sc) {
      var b = el("button", "suite-chip", sc.label);
      b.type = "button";
      b.addEventListener("click", function () { loadScenario(sc); });
      scenRow.appendChild(b);
    });

    checkBtn.addEventListener("click", evaluate);
    restoreBtn.addEventListener("click", function () { loadScenario(activeScen); });
    loadScenario(DATA.guardrails.scenarios[0]);
  }

  // --------------------------------------------------------------------------
  // Workflow 5: Accounts & Multi-Currency Reconciliation
  // --------------------------------------------------------------------------
  function mountAccounts() {
    var root = document.getElementById("stage-accounts");
    if (!root) return;
    clear(root);
    root.appendChild(statusBar("Continuing Caledonian North Sea film \u00b7 GBP/USD/EUR/NOK"));

    var d = DATA.accounts;
    var filterCur = "ALL";
    var mode = "flags";
    var selectedRef = "CN-2026-07";

    var grid = el("div", "suite-grid");
    var left = el("div", "suite-card");
    var right = el("div", "suite-card");
    grid.appendChild(left);
    grid.appendChild(right);
    root.appendChild(grid);

    var lHead = el("div", "suite-card__head");
    lHead.appendChild(el("h3", "", d.client));
    lHead.appendChild(el("span", "suite-pill suite-pill--gold", d.period));
    left.appendChild(lHead);

    var kpis = el("div", "accounts-kpis");
    [
      ["FY 2025/26 Total", "\u00a32,478,660"],
      ["Non-GBP Exposure", "83.4% (\u00a32.07m)"],
      ["Exceptions Held", "3 Items"]
    ].forEach(function (p) {
      var box = el("div", "crm-kv__box");
      box.appendChild(el("span", "crm-kv__label", p[0]));
      box.appendChild(el("span", "crm-kv__val", p[1]));
      kpis.appendChild(box);
    });
    left.appendChild(kpis);

    // Stacked FX exposure bar (USD teal, EUR gold, NOK slate, GBP ink).
    var bar = el("div", "accounts-bar");
    bar.setAttribute("role", "img");
    bar.setAttribute(
      "aria-label",
      "FX revenue split: USD 45.1%, EUR 23.5%, NOK 14.7%, GBP 16.6%"
    );
    var legend = el("div", "accounts-legend");
    [
      [45.1, "#115e59", "USD 45.1%"],
      [23.5, "#8a5d12", "EUR 23.5%"],
      [14.7, "#64748b", "NOK 14.7%"],
      [16.6, "#0f172a", "GBP 16.6%"]
    ].forEach(function (seg) {
      var s = el("div", "");
      s.style.width = seg[0] + "%";
      s.style.background = seg[1];
      bar.appendChild(s);

      var item = el("span", "accounts-legend__item");
      var sw = el("span", "accounts-legend__swatch");
      sw.style.background = seg[1];
      sw.setAttribute("aria-hidden", "true");
      item.appendChild(sw);
      item.appendChild(el("span", "", seg[2]));
      legend.appendChild(item);
    });
    left.appendChild(bar);
    left.appendChild(legend);

    var filterRow = el("div", "suite-chips");
    left.appendChild(filterRow);

    var listBox = el("div", "suite-list");
    left.appendChild(listBox);

    function renderFilters() {
      clear(filterRow);
      ["ALL", "GBP", "USD", "EUR", "NOK", "EXC"].forEach(function (code) {
        var lbl =
          code === "EXC"
            ? "Exceptions (3)"
            : code === "ALL"
              ? "Key items (7 of 14)"
              : code;
        var b = el("button", "suite-chip", lbl);
        b.type = "button";
        b.classList.toggle("is-active", filterCur === code);
        b.addEventListener("click", function () {
          filterCur = code;
          renderFilters();
          renderRows();
        });
        filterRow.appendChild(b);
      });
    }

    function renderRows() {
      clear(listBox);
      d.rows.forEach(function (r) {
        if (filterCur === "EXC" && r.kind === "ok") return;
        if (filterCur !== "ALL" && filterCur !== "EXC" && r.currency !== filterCur) return;
        var btn = el("button", "suite-item");
        btn.type = "button";
        btn.classList.toggle("is-active", r.ref === selectedRef);
        var top = el("div", "");
        top.style.display = "flex";
        top.style.justifyContent = "space-between";
        top.style.gap = "0.5rem";
        top.style.flexWrap = "wrap";
        top.appendChild(el("strong", "", r.ref + " \u00b7 " + r.currency));
        top.appendChild(el("span", "suite-pill suite-pill--" + r.kind, r.status));
        btn.appendChild(top);
        btn.appendChild(
          el("div", "demo-muted-copy", "Billed: " + r.billed + " | Bank: " + r.received)
        ).style.fontSize = "0.82rem";
        btn.addEventListener("click", function () {
          selectedRef = r.ref;
          renderRows();
          renderRight();
        });
        listBox.appendChild(btn);
      });
    }

    function renderRight() {
      clear(right);
      var row = d.rows.filter(function (x) { return x.ref === selectedRef; })[0] || d.rows[2];
      var head = el("div", "suite-card__head");
      head.appendChild(el("h3", "", "Inspect " + row.ref + " (" + row.currency + ")"));
      head.appendChild(el("span", "suite-pill suite-pill--" + row.kind, row.status));
      right.appendChild(head);

      var modeRow = el("div", "suite-chips");
      [
        ["flags", "Flag discrepancies only"],
        ["chaser", "Draft polite fee chaser"]
      ].forEach(function (m) {
        var b = el("button", "suite-chip", m[1]);
        b.type = "button";
        b.classList.toggle("is-active", mode === m[0]);
        b.addEventListener("click", function () { mode = m[0]; renderRight(); });
        modeRow.appendChild(b);
      });
      right.appendChild(modeRow);

      if (mode === "chaser" && row.chaser) {
        right.appendChild(el("div", "suite-pre", row.chaser));
        right.appendChild(copyBtn("Copy fee chaser", function () { return row.chaser; }));
      } else {
        right.appendChild(el("p", "demo-muted-copy", row.detail));
        if (mode === "chaser" && !row.chaser) {
          right.appendChild(el("p", "suite-seal", "Matched in full \u2014 no chaser required."));
        }
      }

      var ageHead = el("div", "demo-small-label", "Aged Debtors & Xero/Sage CSV Batch");
      ageHead.style.marginTop = "1rem";
      right.appendChild(ageHead);
      var ageRow = el("div", "suite-chips");
      ageRow.style.marginTop = "0.4rem";
      d.ageing.forEach(function (a) {
        ageRow.appendChild(el("span", "suite-pill suite-pill--gold", a.band + ": " + a.amount));
      });
      right.appendChild(ageRow);

      var csvPre = el("pre", "accounts-csv", d.csvPreview);
      right.appendChild(csvPre);
      right.appendChild(copyBtn("Copy CSV batch", function () { return d.csvPreview; }));
      right.appendChild(
        sealNote("Remaining 7 clean invoices reconciled to \u00a31,680,140 (total \u00a32,478,660).")
      );
    }

    renderFilters();
    renderRows();
    renderRight();
  }

  // --------------------------------------------------------------------------
  // Workflow 6: Thread Briefings & Missing-Details Chaser
  // --------------------------------------------------------------------------
  function mountThreads() {
    var root = document.getElementById("stage-threads");
    if (!root) return;
    clear(root);
    root.appendChild(statusBar("8-email chain distilled locally \u00b7 Never re-asks supplied items"));

    var d = DATA.threads;
    var openMsgId = 6;
    var tone = "warm";

    var grid = el("div", "suite-grid");
    var left = el("div", "suite-card");
    var right = el("div", "suite-card");
    grid.appendChild(left);
    grid.appendChild(right);
    root.appendChild(grid);

    var lHead = el("div", "suite-card__head");
    lHead.appendChild(el("h3", "", "Messy 8-Message Chain"));
    lHead.appendChild(el("span", "suite-pill suite-pill--gold", "WM-14"));
    left.appendChild(lHead);

    var msgEls = {};
    var msgList = el("div", "suite-list");
    left.appendChild(msgList);

    function renderMsgs(flashId) {
      clear(msgList);
      d.messages.forEach(function (m) {
        var btn = el("button", "suite-item");
        btn.type = "button";
        var isOpen = m.id === openMsgId;
        btn.classList.toggle("is-active", isOpen);
        if (m.id === flashId) btn.classList.add("is-flash");
        var top = el("div", "");
        top.style.display = "flex";
        top.style.justifyContent = "space-between";
        top.style.gap = "0.4rem";
        top.style.flexWrap = "wrap";
        top.appendChild(el("strong", "", "Msg #" + m.id + " \u00b7 " + m.from));
        top.appendChild(el("span", "demo-muted-copy", m.when)).style.fontSize = "0.78rem";
        btn.appendChild(top);
        if (isOpen) {
          btn.appendChild(el("p", "demo-muted-copy", m.body)).style.marginTop = "0.45rem";
        }
        var pCls = /FLAG|MISSING|Outdated|SHIFT/.test(m.tag) ? "warn" : "ok";
        btn.appendChild(el("span", "suite-pill suite-pill--" + pCls, m.tag)).style.marginTop = "0.35rem";
        btn.addEventListener("click", function () {
          openMsgId = m.id;
          renderMsgs(0);
        });
        msgList.appendChild(btn);
        msgEls[m.id] = btn;
      });
    }

    function renderRight() {
      clear(right);
      var head = el("div", "suite-card__head");
      head.appendChild(el("h3", "", "Executive Brief & Chaser"));
      head.appendChild(el("span", "suite-pill suite-pill--warn", "5 Verified \u00b7 3 Missing"));
      right.appendChild(head);

      var bList = el("div", "suite-list");
      d.brief.forEach(function (b) {
        var row = el("div", "guard-check-row");
        row.style.flexDirection = "column";
        row.appendChild(el("span", "", b.text));
        var refs = el("div", "suite-chips");
        refs.style.marginBottom = "0";
        b.refs.forEach(function (id) {
          var jb = el("button", "suite-chip", "[Msg #" + id + "]");
          jb.type = "button";
          jb.addEventListener("click", function () {
            openMsgId = id;
            renderMsgs(id);
            if (msgEls[id] && msgEls[id].scrollIntoView) {
              msgEls[id].scrollIntoView({ behavior: "smooth", block: "nearest" });
            }
          });
          refs.appendChild(jb);
        });
        row.appendChild(refs);
        bList.appendChild(row);
      });
      right.appendChild(bList);

      var chkHead = el("div", "demo-small-label", "Intake Checklist (5 / 8 Supplied)");
      chkHead.style.marginTop = "0.9rem";
      right.appendChild(chkHead);
      var cWrap = el("div", "suite-chips");
      cWrap.style.marginTop = "0.4rem";
      d.checklist.forEach(function (item) {
        cWrap.appendChild(
          el(
            "span",
            "suite-pill suite-pill--" + (item.ok ? "ok" : "bad"),
            (item.ok ? "\u2713 " : "\u2717 ") + item.item
          )
        );
      });
      right.appendChild(cWrap);

      var toneRow = el("div", "suite-chips");
      [
        ["warm", "Warm & Courteous"],
        ["firm", "Firm Deadline Reminder"]
      ].forEach(function (t) {
        var b = el("button", "suite-chip", t[1]);
        b.type = "button";
        b.classList.toggle("is-active", tone === t[0]);
        b.addEventListener("click", function () { tone = t[0]; renderRight(); });
        toneRow.appendChild(b);
      });
      right.appendChild(toneRow);

      var draftText = d.drafts[tone];
      right.appendChild(el("div", "suite-pre", draftText));
      right.appendChild(copyBtn("Copy chaser draft", function () { return draftText; }));
      right.appendChild(sealNote());
    }

    renderMsgs(0);
    renderRight();
  }

  // --------------------------------------------------------------------------
  // Workflow 7: Voice Note -> Formal Letter, Tasks & Calendar
  // --------------------------------------------------------------------------
  function mountVoice() {
    var root = document.getElementById("stage-voice");
    if (!root) return;
    clear(root);
    root.appendChild(
      statusBar("Simulated offline dictation \u00b7 Zero cloud audio upload")
    );

    var presetIdx = 0;
    var activeSeg = REDUCED_MOTION ? 99 : 0;
    var outTab = "letter";
    var staged = false;
    var timer = null;

    var grid = el("div", "suite-grid");
    var left = el("div", "suite-card");
    var right = el("div", "suite-card");
    grid.appendChild(left);
    grid.appendChild(right);
    root.appendChild(grid);

    var pRow = el("div", "suite-chips");
    left.appendChild(pRow);

    var playerRow = el("div", "suite-chips");
    var playBtn = el("button", "suite-btn suite-btn--primary", "Simulate dictation");
    playBtn.type = "button";
    var skipBtn = el("button", "suite-btn", "Skip to result");
    skipBtn.type = "button";
    var resetBtn = el("button", "suite-btn", "Restart");
    resetBtn.type = "button";
    playerRow.appendChild(playBtn);
    playerRow.appendChild(skipBtn);
    playerRow.appendChild(resetBtn);
    left.appendChild(playerRow);

    var wave = el("div", "voice-wave");
    var bars = [];
    [25, 55, 80, 45, 95, 60, 40, 85, 70, 35, 90, 50, 65, 30, 75, 45].forEach(function (h) {
      var s = el("span", "");
      s.style.height = h + "%";
      wave.appendChild(s);
      bars.push(s);
    });
    left.appendChild(wave);

    var segBox = el("div", "suite-list");
    left.appendChild(segBox);

    left.appendChild(
      sealNote(
        "Recording Consent Notice: Installed systems process audio strictly " +
          "on-site and require transparent participant notice under UK GDPR " +
          "and the Investigatory Powers Act 2016."
      )
    );

    function stopTimer() {
      if (timer) {
        clearInterval(timer);
        timer = null;
      }
      playBtn.textContent = "Simulate dictation";
    }
    stopVoiceTimer = stopTimer;

    function renderLeft() {
      var p = DATA.voice.presets[presetIdx];
      clear(pRow);
      DATA.voice.presets.forEach(function (pr, i) {
        var b = el("button", "suite-chip", pr.label);
        b.type = "button";
        b.classList.toggle("is-active", i === presetIdx);
        b.addEventListener("click", function () {
          stopTimer();
          presetIdx = i;
          staged = false;
          activeSeg = REDUCED_MOTION ? 99 : 0;
          renderLeft();
          renderRight();
        });
        pRow.appendChild(b);
      });

      var litCount = Math.min(
        bars.length,
        Math.round(((activeSeg + 1) / p.segments.length) * bars.length)
      );
      bars.forEach(function (b, idx) {
        b.classList.toggle("is-lit", idx < litCount);
      });

      clear(segBox);
      p.segments.forEach(function (s, idx) {
        var row = el("div", "voice-seg");
        row.classList.toggle("is-active", idx <= activeSeg);
        row.appendChild(el("strong", "", s.t + " \u2014 "));
        row.appendChild(el("span", "", s.text));
        segBox.appendChild(row);
      });
    }

    function renderRight() {
      clear(right);
      var p = DATA.voice.presets[presetIdx];
      var tabs = el("div", "suite-chips");
      [
        ["letter", "Formal Letter"],
        ["tasks", "Action Items (3)"],
        ["invite", "Outlook Invite (.ics)"]
      ].forEach(function (t) {
        var b = el("button", "suite-chip", t[1]);
        b.type = "button";
        b.classList.toggle("is-active", outTab === t[0]);
        b.addEventListener("click", function () { outTab = t[0]; renderRight(); });
        tabs.appendChild(b);
      });
      right.appendChild(tabs);

      if (outTab === "letter") {
        right.appendChild(el("div", "suite-pre", p.letter));
        right.appendChild(copyBtn("Copy formal letter", function () { return p.letter; }));
      } else if (outTab === "tasks") {
        var tl = el("div", "suite-list");
        p.tasks.forEach(function (t) {
          var row = el("div", "guard-check-row");
          row.appendChild(el("span", "", t.text));
          row.appendChild(el("span", "suite-pill suite-pill--gold", t.owner + " \u00b7 " + t.due));
          tl.appendChild(row);
        });
        right.appendChild(tl);
      } else {
        var kv = el("div", "crm-kv");
        [
          ["Event", p.invite.title],
          ["When", p.invite.when],
          ["Where", p.invite.where],
          ["Attendees", p.invite.attendees]
        ].forEach(function (pair) {
          var box = el("div", "crm-kv__box");
          box.appendChild(el("span", "crm-kv__label", pair[0]));
          box.appendChild(el("span", "crm-kv__val", pair[1]));
          kv.appendChild(box);
        });
        right.appendChild(kv);
        var stageBtn = el(
          "button",
          "suite-btn " + (staged ? "suite-btn--teal" : "suite-btn--primary"),
          staged ? "Staged locally \u2014 awaiting your send \u2713" : "Stage invite in Outlook (Draft)"
        );
        stageBtn.type = "button";
        stageBtn.addEventListener("click", function () { staged = !staged; renderRight(); });
        right.appendChild(stageBtn);
      }
      right.appendChild(sealNote());
    }

    playBtn.addEventListener("click", function () {
      if (timer) { stopTimer(); return; }
      var total = DATA.voice.presets[presetIdx].segments.length;
      if (activeSeg >= total - 1) activeSeg = -1;
      playBtn.textContent = "Pause simulation";
      timer = setInterval(function () {
        activeSeg += 1;
        renderLeft();
        if (activeSeg >= total - 1) stopTimer();
      }, 900);
    });
    skipBtn.addEventListener("click", function () {
      stopTimer();
      activeSeg = DATA.voice.presets[presetIdx].segments.length;
      renderLeft();
    });
    resetBtn.addEventListener("click", function () {
      stopTimer();
      activeSeg = 0;
      staged = false;
      renderLeft();
      renderRight();
    });

    renderLeft();
    renderRight();
  }

  // --------------------------------------------------------------------------
  // Workflow 8: Instant Form Auto-Fill (Guided Form Assist)
  // --------------------------------------------------------------------------
  function mountForms() {
    var root = document.getElementById("stage-forms");
    if (!root) return;
    clear(root);
    root.appendChild(
      statusBar("Guided Form Assist \u00b7 Human sign-off gate locked until confirmed")
    );

    var d = DATA.forms;
    var filled = false;
    var hoveredId = "";
    var claimsVal = "";
    var reviewerTick = false;
    var approved = false;

    var grid = el("div", "suite-grid");
    var left = el("div", "suite-card");
    var right = el("div", "suite-card");
    grid.appendChild(left);
    grid.appendChild(right);
    root.appendChild(grid);

    var lHead = el("div", "suite-card__head");
    lHead.appendChild(el("h3", "", "Unstructured Client Email & Note"));
    lHead.appendChild(el("span", "suite-pill suite-pill--gold", "Belsize Gallery Ltd"));
    left.appendChild(lHead);

    var srcBox = el("div", "form-source-box");
    var spanRefs = [];
    d.sourceParts.forEach(function (part) {
      if (part.id) {
        var sp = el("span", "form-source-span", part.text);
        sp.setAttribute("data-src-id", part.id);
        srcBox.appendChild(sp);
        spanRefs.push(sp);
      } else {
        srcBox.appendChild(document.createTextNode(part.text));
      }
    });
    left.appendChild(srcBox);

    var btnRow = el("div", "suite-chips");
    btnRow.style.marginTop = "0.9rem";
    var fillBtn = el("button", "suite-btn suite-btn--primary", "Auto-fill from client pack");
    fillBtn.type = "button";
    var resetBtn = el("button", "suite-btn", "Reset");
    resetBtn.type = "button";
    btnRow.appendChild(fillBtn);
    btnRow.appendChild(resetBtn);
    left.appendChild(btnRow);

    function highlightSource(id) {
      hoveredId = id || "";
      spanRefs.forEach(function (sp) {
        sp.classList.toggle("is-hl", !!hoveredId && sp.getAttribute("data-src-id") === hoveredId);
      });
    }

    function renderForm() {
      clear(right);
      var head = el("div", "suite-card__head");
      head.appendChild(el("h3", "", "UK Onboarding & Transit Proposal"));
      var headPill = el("span", "suite-pill suite-pill--gold", "Empty");
      head.appendChild(headPill);
      right.appendChild(head);

      var list = el("div", "suite-list");
      d.fields.forEach(function (f) {
        var row = el("div", "autofill-row");
        row.setAttribute("tabindex", "0");
        var meta = el("div", "autofill-row__meta");
        meta.appendChild(el("strong", "", f.label));
        if (filled) {
          meta.appendChild(el("span", "suite-pill suite-pill--ok", f.conf + " \u00b7 " + f.src));
        }
        row.appendChild(meta);
        var val = el("div", "", filled ? f.value : "\u2014");
        val.style.fontWeight = filled ? "700" : "400";
        row.appendChild(val);
        function enter() {
          row.classList.add("is-hover");
          if (filled) highlightSource(f.id);
        }
        function leave() {
          row.classList.remove("is-hover");
          highlightSource("");
        }
        row.addEventListener("mouseenter", enter);
        row.addEventListener("mouseleave", leave);
        row.addEventListener("focus", enter);
        row.addEventListener("blur", leave);
        row.addEventListener("click", function () {
          if (filled) highlightSource(hoveredId === f.id ? "" : f.id);
        });
        list.appendChild(row);
      });

      // Field 10: Deliberate missing compliance declaration.
      var f10 = el("div", "autofill-row is-missing");
      var f10Meta = el("div", "autofill-row__meta");
      var f10Label = el("label", "", "10. Prior 5-Year Claims / Loss History");
      f10Label.setAttribute("for", "form-f10-claims");
      f10Label.style.fontWeight = "700";
      f10Meta.appendChild(f10Label);
      var f10Pill = el("span", "suite-pill suite-pill--warn", "MISSING \u2014 Confirm required");
      f10Meta.appendChild(f10Pill);
      f10.appendChild(f10Meta);
      var f10Input = el("input", "demo-input");
      f10Input.id = "form-f10-claims";
      f10Input.type = "text";
      f10Input.value = claimsVal;
      f10Input.placeholder = "Not in client email — enter confirmation...";
      f10Input.addEventListener("input", function () {
        claimsVal = f10Input.value;
        approved = false;
        syncGate();
      });
      f10.appendChild(f10Input);
      var sampleBtn = el("button", "suite-btn", "Fill sample confirmation");
      sampleBtn.type = "button";
      sampleBtn.style.marginTop = "0.45rem";
      sampleBtn.style.minHeight = "34px";
      sampleBtn.style.fontSize = "0.78rem";
      sampleBtn.addEventListener("click", function () {
        claimsVal = "Confirmed: zero prior claims in the past 5 years.";
        f10Input.value = claimsVal;
        approved = false;
        syncGate();
      });
      f10.appendChild(sampleBtn);
      list.appendChild(f10);
      right.appendChild(list);

      var tickWrap = el("label", "guard-check-row");
      tickWrap.style.marginTop = "0.85rem";
      var chk = document.createElement("input");
      chk.type = "checkbox";
      chk.checked = reviewerTick;
      chk.addEventListener("change", function () {
        reviewerTick = chk.checked;
        approved = false;
        syncGate();
      });
      var tickSpan = el("span", "", "Verified by named reviewer (human sign-off)");
      tickWrap.appendChild(chk);
      tickWrap.appendChild(tickSpan);
      right.appendChild(tickWrap);

      var submitBtn = el("button", "suite-btn suite-btn--teal", "");
      submitBtn.type = "button";
      submitBtn.style.marginTop = "0.75rem";
      submitBtn.style.width = "100%";
      submitBtn.addEventListener("click", function () {
        approved = true;
        syncGate();
      });
      right.appendChild(submitBtn);

      var gateNote = el("div", "suite-seal", "");
      right.appendChild(gateNote);

      function syncGate() {
        var hasClaims = claimsVal.trim().length > 0;
        var ready = filled && hasClaims && reviewerTick;

        if (!filled) {
          headPill.className = "suite-pill suite-pill--gold";
          headPill.textContent = "Empty";
        } else if (hasClaims) {
          headPill.className = "suite-pill suite-pill--ok";
          headPill.textContent = "10 / 10 Ready";
        } else {
          headPill.className = "suite-pill suite-pill--warn";
          headPill.textContent = "9 / 10 \u00b7 1 Missing";
        }

        f10.classList.toggle("is-missing", !hasClaims);
        f10Pill.className =
          "suite-pill suite-pill--" + (hasClaims ? "ok" : "warn");
        f10Pill.textContent = hasClaims
          ? "Confirmed by human"
          : "MISSING \u2014 Confirm required";

        submitBtn.disabled = !ready;
        if (approved && ready) {
          submitBtn.textContent = "Ready for portal submission \u00b7 Audit trail logged \u2713";
          gateNote.textContent = "Logged locally with named reviewer approval.";
        } else if (ready) {
          submitBtn.textContent = "Approve & Stage Submission";
          gateNote.textContent = "All 10 fields verified \u2014 ready for approval.";
        } else {
          submitBtn.textContent = "Paused \u2014 Complete Field 10 & Reviewer Tick";
          gateNote.textContent = "Hard lock prevents incomplete submissions.";
        }
      }
      syncGate();
    }

    fillBtn.addEventListener("click", function () {
      filled = true;
      renderForm();
    });
    resetBtn.addEventListener("click", function () {
      filled = false;
      claimsVal = "";
      reviewerTick = false;
      approved = false;
      highlightSource("");
      renderForm();
    });

    renderForm();
  }

  function boot() {
    initWorkspace();
    mountCrm();
    mountArchive();
    mountGuardrails();
    mountAccounts();
    mountThreads();
    mountVoice();
    mountForms();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
