/**
 * ============================================================================
 * FILE: js/app.js
 * ============================================================================
 *
 * PURPOSE:
 * Primary User Interface (UI) controller for the Hampstead and North West (NW)
 * London private practice website. Coordinates brand token injection, the
 * four-practice "A typical morning" demo, the interactive return estimator,
 * and the enquiry form builder.
 *
 * WHAT THIS FILE IS NOT FOR:
 * - Does not transmit user inputs to any external analytics or cloud server.
 *
 * INVARIANTS:
 * 1. All brand strings are populated from SITE_CONFIG in js/config.js.
 * 2. Every interactive control is keyboard accessible and updates Accessible
 *    Rich Internet Applications (ARIA) attributes synchronously.
 * 3. Customer-facing strings use British English conventions throughout.
 * ============================================================================
 */

import {
  SITE_CONFIG,
  VERTICAL_DEMOS
} from "./config.js?v=20261224a";

/**
 * Step 1: Populate all Document Object Model (DOM) nodes carrying data-brand
 * attributes from SITE_CONFIG so the provisional To Be Confirmed (TBC) brand
 * can be updated in one place.
 */
function applyBrandConfig() {
  // 1. Map data attribute keys to SITE_CONFIG values.
  const bindings = {
    "brand-name": SITE_CONFIG.brandName,
    "brand-monogram": SITE_CONFIG.brandMonogram,
    "brand-badge": SITE_CONFIG.brandStatusBadge,
    "brand-tagline": SITE_CONFIG.brandTagline,
    "brand-role": SITE_CONFIG.principalRole,
    "brand-postcodes": SITE_CONFIG.primaryPostcodes,
    "brand-email": SITE_CONFIG.contactEmail,
    "brand-phone": SITE_CONFIG.contactPhoneDisplay,
    "brand-location": SITE_CONFIG.officeLocation,
    "brand-address": SITE_CONFIG.officeAddress,
    "brand-support-label": SITE_CONFIG.immediateSupportLabel
  };

  // 2. Write textContent into every matching element.
  Object.entries(bindings).forEach(([key, value]) => {
    const elements = document.querySelectorAll(`[data-${key}]`);
    elements.forEach((el) => {
      el.textContent = value;
    });
  });

  // 3. Update mailto and tel hyperlinks.
  document.querySelectorAll("[data-brand-email-link]").forEach((el) => {
    el.setAttribute(
      "href",
      `mailto:${SITE_CONFIG.contactEmail}?subject=` +
        encodeURIComponent(
          `Private Consultation Enquiry — ${SITE_CONFIG.brandName}`
        )
    );
  });

  document.querySelectorAll("[data-brand-phone-link]").forEach((el) => {
    el.setAttribute("href", `tel:${SITE_CONFIG.contactPhoneHref}`);
  });

  document.querySelectorAll("[data-brand-support-link]").forEach((el) => {
    el.setAttribute("href", SITE_CONFIG.immediateSupportSite);
  });

  // 4. Populate the neighbourhood coverage pills if container exists.
  const hoodContainer = document.getElementById("neighbourhood-pills");
  if (hoodContainer) {
    hoodContainer.innerHTML = "";
    SITE_CONFIG.neighbourhoods.forEach((name) => {
      const span = document.createElement("span");
      span.className = "postcode-pill";
      span.textContent = name;
      hoodContainer.appendChild(span);
    });
  }
}

/**
 * Step 2: Render the selected practice type inside the "A typical morning"
 * demo panel.
 *
 * @param {string} verticalId - Key in VERTICAL_DEMOS.
 */
function selectVerticalDemo(verticalId) {
  const demo = VERTICAL_DEMOS[verticalId];
  if (!demo) {
    console.warn("Unknown vertical demo ID:", verticalId);
    return;
  }

  // 1. Update tab button active states, ARIA attributes, and mobile select.
  document.querySelectorAll("[data-vertical-tab]").forEach((btn) => {
    const isMatch = btn.getAttribute("data-vertical-tab") === verticalId;
    btn.classList.toggle("is-active", isMatch);
    btn.setAttribute("aria-selected", isMatch ? "true" : "false");
  });
  const mobileSelect = document.getElementById("daily-screen-select");
  if (mobileSelect && mobileSelect.value !== verticalId) {
    mobileSelect.value = verticalId;
  }

  // 2. Populate header metadata inside the simulated daily screen.
  const badgeEl = document.getElementById("demo-screen-badge");
  const titleEl = document.getElementById("demo-screen-title");
  const summaryEl = document.getElementById("demo-screen-summary");
  const digestEl = document.getElementById("demo-screen-digest");
  const guaranteeEl = document.getElementById("demo-screen-guarantee");

  if (badgeEl) badgeEl.textContent = demo.badge;
  if (titleEl) titleEl.textContent = demo.headline;
  if (summaryEl) summaryEl.textContent = demo.summary;
  if (digestEl) digestEl.textContent = demo.digestTime;
  if (guaranteeEl) guaranteeEl.textContent = demo.guarantee;

  // 3. Populate top-level key performance indicators.
  const statsContainer = document.getElementById("demo-screen-stats");
  if (statsContainer) {
    statsContainer.innerHTML = demo.stats
      .map(
        (stat) => `
        <div class="screen-stat screen-stat--${stat.tone}">
          <span class="screen-stat__label">${stat.label}</span>
          <strong class="screen-stat__value">${stat.value}</strong>
        </div>
      `
      )
      .join("");
  }

  // 4. Populate the simulated priority queue items.
  const queueContainer = document.getElementById("demo-screen-queue");
  if (queueContainer) {
    queueContainer.innerHTML = demo.queueItems
      .map(
        (item) => `
        <div class="queue-row">
          <div class="queue-row__meta">
            <span class="queue-row__priority">${item.priority}</span>
            <span class="queue-row__timer">${item.timer}</span>
          </div>
          <div class="queue-row__main">
            <h4 class="queue-row__client">${item.client}</h4>
            <p class="queue-row__matter">${item.matter}</p>
          </div>
          <div class="queue-row__footer">
            <span class="queue-row__status">${item.status}</span>
            <code class="queue-row__ref">${item.sourceRef}</code>
          </div>
        </div>
      `
      )
      .join("");
  }

}

/**
 * Step 3: Initialise the Private Hampstead Consultation & Audit Enquiry form.
 * Generates a formatted, zero-cloud local email or clipboard brief.
 */
function initConsultationBuilder() {
  const form = document.getElementById("audit-enquiry-form");
  const statusEl = document.getElementById("enquiry-status-message");
  const copyBtn = document.getElementById("copy-enquiry-btn");

  if (!form) {
    return;
  }

  function buildMessagePayload() {
    const name =
      (document.getElementById("enquiry-name") || {}).value ||
      "Senior Principal";
    const practice =
      (document.getElementById("enquiry-practice") || {}).value ||
      "NW London Practice";
    const postcode =
      (document.getElementById("enquiry-postcode") || {}).value || "NW3";
    const bottleneck =
      (document.getElementById("enquiry-bottleneck") || {}).value ||
      "Initial email classification system (£5,000–£10,000 consultancy + hardware)";

    const subject = `Private Consultation (${postcode}) — ${practice}`;
    const body = [
      `Hello ${SITE_CONFIG.brandName},`,
      "",
      `I would like to arrange a short, discreet coffee or on-site discussion in ${postcode}.`,
      "",
      `Principal / Partner: ${name}`,
      `Practice / Chambers: ${practice}`,
      `Primary Interest: ${bottleneck}`,
      "",
      "Kind regards,",
      name
    ].join("\n");

    return { subject, body };
  }

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const { subject, body } = buildMessagePayload();
    const mailtoUrl =
      `mailto:${SITE_CONFIG.contactEmail}?subject=` +
      encodeURIComponent(subject) +
      `&body=` +
      encodeURIComponent(body);

    if (statusEl) {
      statusEl.textContent =
        "Opening your local email client with a pre-addressed private note " +
        "(zero data sent to any web server).";
    }
    window.location.href = mailtoUrl;
  });

  if (copyBtn) {
    copyBtn.addEventListener("click", async () => {
      const { subject, body } = buildMessagePayload();
      const fullText = `To: ${SITE_CONFIG.contactEmail}\nSubject: ${subject}\n\n${body}`;
      try {
        await navigator.clipboard.writeText(fullText);
        if (statusEl) {
          statusEl.textContent =
            "Enquiry details copied to your clipboard. Send at your convenience.";
        }
      } catch (_err) {
        if (statusEl) {
          statusEl.textContent = `Direct email: ${SITE_CONFIG.contactEmail}`;
        }
      }
    });
  }
}

let onExternalSceneSelect = null;

/**
 * Step 4: Initialise the full-screen Cinema Opener video, including
 * smooth Frame-0 reveal, Pause/Play control, scroll-position pausing when
 * covered by the Warm Paper sheet, replay smooth-scroll, iOS Low Power Mode
 * fallback, and orientation source switching.
 */
function initCinemaOpener() {
  const opener = document.getElementById("cinema-top");
  const video = document.getElementById("hero-cinema-video");
  const pauseBtn = document.getElementById("cinema-pause-btn");

  if (!opener || !video) {
    return;
  }

  const reducedMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
  ).matches;
  if (reducedMotion) {
    video.pause();
    return;
  }

  const replayLinks = document.querySelectorAll(".hero-replay-link");
  replayLinks.forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      window.scrollTo({ top: 0, behavior: reducedMotion ? "auto" : "smooth" });
      userPaused = false;
      posterFallbackActive = false;
      hideLiveScreen();
      video.style.display = "";
      if (pauseBtn) pauseBtn.hidden = false;
      video.currentTime = 0;
      video.play().catch(fallbackToPoster);
      syncHeadline(0, false);
      syncEndState();
      syncButtonUI();
    });
  });

  const pauseIcon = pauseBtn
    ? pauseBtn.querySelector(".cinema-icon-pause")
    : null;
  const playIcon = pauseBtn
    ? pauseBtn.querySelector(".cinema-icon-play")
    : null;
  let userPaused = false;
  let posterFallbackActive = false;
  let posterCycleTimer = null;
  let thinkingTimer = null;

  const stage = opener.querySelector(".cinema-opener__stage");
  const headlineEl = document.getElementById("cinema-headline");
  const headlineBeats = headlineEl
    ? headlineEl.querySelectorAll("[data-headline-beat]")
    : [];
  const liveScreen = document.getElementById("cinema-live-screen");
  const lsRecents = document.getElementById("live-screen-recents");
  const lsRecentCount = document.getElementById("live-screen-recent-count");
  const lsPill = document.getElementById("live-screen-pill");
  const lsQuery = document.getElementById("live-screen-query");
  const lsSummaryContent = document.getElementById(
    "live-screen-summary-content"
  );
  const lsSummaryView = document.getElementById("live-screen-summary-view");
  const lsThreadView = document.getElementById("live-screen-thread-view");
  const lsNewView = document.getElementById("live-screen-new-view");
  const lsBackBtn = document.getElementById("live-screen-back-btn");
  const lsNewBackBtn = document.getElementById("live-screen-new-back-btn");
  const lsNewBtn = document.getElementById("live-screen-new-btn");
  const lsMobileNewBtn = document.getElementById("live-screen-mobile-new-btn");
  const lsStatusBtn = document.getElementById("live-screen-status-btn");
  const lsPrivacyBtn = document.getElementById("live-screen-privacy-btn");
  const lsStatusPopover = document.getElementById(
    "live-screen-status-popover"
  );
  const lsPopoverEyebrow = document.getElementById(
    "live-screen-popover-eyebrow"
  );
  const lsPopoverList = document.getElementById("live-screen-popover-list");
  const lsStatusClose = document.getElementById("live-screen-status-close");
  const lsLocalTag = document.getElementById("live-screen-local-tag");
  const lsThinkingLabel = document.getElementById("live-screen-thinking-label");
  const lsThreadActionsLabel = document.getElementById(
    "live-screen-thread-actions-label"
  );
  const lsThreadChips = document.getElementById("live-screen-thread-chips");
  const lsGreeting = document.getElementById("live-screen-greeting");
  const lsGreetingSub = document.getElementById("live-screen-greeting-sub");
  const lsStarterList = document.getElementById("live-screen-starter-list");
  const lsComposer = document.getElementById("live-screen-composer");
  const lsInput = document.getElementById("live-screen-input");
  const lsSendBtn = document.getElementById("live-screen-send-btn");
  const lsActiveQ = document.getElementById("live-screen-active-q");
  const lsThinking = document.getElementById("live-screen-thinking");
  const lsAnswerCard = document.getElementById("live-screen-answer-card");
  const lsAnswerTitle = document.getElementById("live-screen-answer-title");
  const lsAnswerBody = document.getElementById("live-screen-answer-body");
  const lsAnswerSource = document.getElementById("live-screen-answer-source");
  const lsDemoLink = document.getElementById("live-screen-demo-link");
  const lsBody = document.getElementById("live-screen-body");
  const lsSummaryChips = lsSummaryView
    ? lsSummaryView.querySelectorAll("[data-live-followup]")
    : [];
  const lsState = {
    view: "SUMMARY",
    activeRecentIdx: 0,
    activeFollowupIdx: -1,
    popoverAnchor: "none",
    popoverTrigger: null,
    isThinking: false
  };
  const exploreCue = document.getElementById("cinema-explore-cue");
  const exploreCueLabel = exploreCue
    ? exploreCue.querySelector(".cinema-explore-cue__label")
    : null;

  const portraitMq = window.matchMedia(
    "(max-width: 720px), (max-aspect-ratio: 3/4)"
  );
  const containMq = window.matchMedia("(min-aspect-ratio: 12/5)");

  const fallbackScene = {
    id: "city-office",
    desktopPoster: "img/hero-office-poster-desktop.webp?v=5",
    mobilePoster: "img/hero-office-poster-mobile.webp?v=4",
    desktopVideo: "img/hero-office-desktop.mp4?v=5",
    mobileVideo: "img/hero-office-mobile.mp4?v=4",
    alt:
      "Sunlit London executive office with a centred monitor and compact " +
      "brushed-silver local AI mini-PC beside it"
  };
  const scene = window.__HC_HERO_SCENE || fallbackScene;
  const allScenes =
    Array.isArray(window.__HC_HERO_SCENES) && window.__HC_HERO_SCENES.length
      ? window.__HC_HERO_SCENES
      : [scene];
  let currentScene = scene;
  const sceneBtns = document.querySelectorAll("[data-scene-select]");

  // Synchronise active styling and aria-pressed state on selector buttons.
  function syncSceneButtons(activeId) {
    sceneBtns.forEach((btn) => {
      const isActive = btn.getAttribute("data-scene-select") === activeId;
      btn.classList.toggle("is-active", isActive);
      btn.setAttribute("aria-pressed", isActive ? "true" : "false");
    });
  }

  function syncButtonUI() {
    if (!pauseBtn) return;
    const isEnded = Boolean(video.ended);
    const isPaused = video.paused || isEnded;
    const label = isEnded
      ? "Replay office film"
      : isPaused
        ? "Play office film"
        : "Pause office film";
    pauseBtn.classList.toggle("is-paused", isPaused);
    pauseBtn.setAttribute("aria-pressed", isPaused ? "true" : "false");
    pauseBtn.setAttribute("aria-label", label);
    pauseBtn.setAttribute("title", label);
    if (pauseIcon) pauseIcon.hidden = isPaused;
    if (playIcon) playIcon.hidden = !isPaused;
  }

  // Cycle two dramatic opening lines across the establishing shot and fade out.
  function setActiveBeat(beatIndex) {
    headlineBeats.forEach((beat, idx) => {
      beat.classList.toggle("is-active", idx === beatIndex);
    });
  }

  function syncHeadline(currentTime, isEnded) {
    if (!headlineEl || !headlineBeats.length) return;
    if (isEnded || currentTime >= 4.1) {
      headlineEl.classList.add("is-hidden");
      return;
    }
    headlineEl.classList.remove("is-hidden");
    setActiveBeat(currentTime < 2.0 ? 0 : 1);
  }

  function stopPosterHeadlineCycle() {
    if (posterCycleTimer !== null) {
      window.clearInterval(posterCycleTimer);
      posterCycleTimer = null;
    }
  }

  function startPosterHeadlineCycle() {
    if (!headlineEl || headlineBeats.length < 2) return;
    stopPosterHeadlineCycle();
    let idx = 0;
    headlineEl.classList.remove("is-hidden");
    setActiveBeat(idx);
    posterCycleTimer = window.setInterval(() => {
      idx = (idx + 1) % headlineBeats.length;
      setActiveBeat(idx);
    }, 3200);
  }

  // Helper to construct a DOM node with optional class and text content.
  function makeEl(tag, className, text) {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined) el.textContent = text;
    return el;
  }

  function clearThinkingTimer() {
    if (thinkingTimer !== null) {
      window.clearTimeout(thinkingTimer);
      thinkingTimer = null;
    }
  }

  // Project active scene monitor rectangle onto rendered <video> bounds.
  function positionLiveScreen() {
    if (!liveScreen || !stage) return;
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    const cw = stage.clientWidth;
    const ch = stage.clientHeight;
    if (!cw || !ch) return;

    const isPortrait = portraitMq.matches;
    const vw = isPortrait ? 540 : 1440;
    const vh = isPortrait ? 960 : 810;
    const box = isPortrait ? MOBILE_CARD_BOX : mon.deskBox;
    const isContain = containMq.matches && !isPortrait;
    const scale = isContain
      ? Math.min(cw / vw, ch / vh)
      : Math.max(cw / vw, ch / vh);
    const offX = (cw - vw * scale) / 2;
    const offY = (ch - vh * scale) / 2;

    const rLeft = offX + box[0] * scale;
    const rTop = offY + box[1] * scale;
    const rRight = offX + box[2] * scale;
    const rBottom = offY + box[3] * scale;

    const padEdge = isPortrait ? 0 : 8;
    const safeBottom = isPortrait
      ? ch - 68
      : cw <= 1180
        ? ch - 114
        : ch - 68;
    const left = Math.max(padEdge, rLeft);
    const right = Math.min(cw - padEdge, rRight);
    const top = Math.max(isPortrait ? 4 : 8, rTop);
    const bottom = Math.min(safeBottom, rBottom);
    const width = Math.max(220, right - left);
    const height = Math.max(220, bottom - top);
    const flushX = isPortrait && (rLeft < 2 || rRight > cw - 2);

    liveScreen.style.left = `${left.toFixed(1)}px`;
    liveScreen.style.top = `${top.toFixed(1)}px`;
    liveScreen.style.width = `${width.toFixed(1)}px`;
    liveScreen.style.height = `${height.toFixed(1)}px`;
    liveScreen.classList.toggle("is-mobile", isPortrait);
    liveScreen.classList.toggle("is-desktop", !isPortrait);
    liveScreen.classList.toggle("is-flush-x", flushX);

    const fontPx = isPortrait
      ? Math.max(12.0, Math.min(16.0, width / 27.5))
      : Math.max(11.2, Math.min(20.5, width / 66));
    liveScreen.style.setProperty("--ls-font", `${fontPx.toFixed(2)}px`);
  }

  function syncSendButtonState() {
    if (!lsSendBtn || !lsInput) return;
    const hasText = lsInput.value.trim().length > 0;
    lsSendBtn.disabled = !hasText;
    lsSendBtn.setAttribute("aria-disabled", hasText ? "false" : "true");
  }

  function syncComposerChrome() {
    const cfg =
      BRIDGE_SCENES[currentScene.id] || BRIDGE_SCENES["city-office"];
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    const isMob = portraitMq.matches;
    if (lsInput) {
      let ph = isMob ? "Ask a follow-up..." : mon.placeholderDone;
      if (lsState.view === "NEW_CHAT") {
        ph = isMob
          ? "Ask a private question..."
          : "Ask a private question across local files...";
      } else if (lsState.view === "RECENT_THREAD") {
        ph = isMob
          ? "Ask about these records..."
          : "Ask across this local workspace...";
      }
      lsInput.setAttribute("placeholder", ph);
    }
    if (lsDemoLink) {
      lsDemoLink.setAttribute("href", cfg.demoHref);
      lsDemoLink.textContent = isMob ? "Full demo \u2192" : cfg.demoLabel;
    }
    syncSendButtonState();
  }

  function renderTableSummary(mon) {
    const frag = document.createDocumentFragment();
    frag.appendChild(
      makeEl("p", "live-screen__result-title", mon.resultTitle)
    );

    const table = makeEl("table", "live-table");
    const thead = makeEl("thead");
    const headRow = makeEl("tr");
    [
      ["CURRENCY", ""],
      ["BILLED AMOUNT", "is-num"],
      ["FX RATE", "is-num"],
      ["GBP EQUIVALENT", "is-num"],
      ["", "live-table__chev"]
    ].forEach(([label, cls]) => {
      headRow.appendChild(makeEl("th", cls, label));
    });
    thead.appendChild(headRow);
    table.appendChild(thead);

    const tbody = makeEl("tbody");
    mon.tableRows.forEach(([cur, native, fx, gbp], idx) => {
      const tr = makeEl("tr", "is-clickable");
      const firstTd = makeEl("td", "is-cur");
      const trigger = makeEl("button", "live-table__row-trigger", cur);
      trigger.setAttribute("type", "button");
      trigger.setAttribute("aria-label", `Inspect ${cur} invoices`);
      trigger.addEventListener("click", (event) => {
        event.stopPropagation();
        enterRowDetail(idx);
      });
      firstTd.appendChild(trigger);
      tr.appendChild(firstTd);
      tr.appendChild(makeEl("td", "is-num", native));
      tr.appendChild(makeEl("td", "is-num", fx));
      tr.appendChild(makeEl("td", "is-num is-gbp", gbp));
      tr.appendChild(makeEl("td", "live-table__chev", "\u203a"));
      tr.addEventListener("click", () => enterRowDetail(idx));
      tbody.appendChild(tr);
    });
    table.appendChild(tbody);

    const tfoot = makeEl("tfoot");
    const totRow = makeEl("tr");
    const lblTd = makeEl("td", "", mon.totalLabel);
    lblTd.setAttribute("colspan", "3");
    totRow.appendChild(lblTd);
    totRow.appendChild(makeEl("td", "is-num is-total-val", mon.totalValue));
    totRow.appendChild(makeEl("td", ""));
    tfoot.appendChild(totRow);
    table.appendChild(tfoot);
    frag.appendChild(table);

    const cards = makeEl("div", "live-fx-cards");
    mon.tableRows.forEach(([cur, native, fx, gbp], idx) => {
      const card = makeEl("button", "live-fx-card is-clickable");
      card.setAttribute("type", "button");
      const left = makeEl("span", "live-fx-card__left");
      left.appendChild(makeEl("span", "live-fx-card__cur", cur));
      left.appendChild(
        makeEl("span", "live-fx-card__meta", `${native} \u00b7 FX ${fx}`)
      );
      card.appendChild(left);
      card.appendChild(makeEl("span", "live-fx-card__gbp", gbp));
      card.appendChild(makeEl("span", "live-row-chevron", "\u203a"));
      card.addEventListener("click", () => enterRowDetail(idx));
      cards.appendChild(card);
    });
    const totCard = makeEl("div", "live-fx-total");
    const totLeft = makeEl("div");
    totLeft.appendChild(
      makeEl("span", "live-fx-total__label", "TOTAL REVENUE (GBP)")
    );
    totLeft.appendChild(
      makeEl("span", "live-fx-total__sub", "All currencies converted")
    );
    totCard.appendChild(totLeft);
    totCard.appendChild(makeEl("span", "live-fx-total__val", mon.totalValue));
    cards.appendChild(totCard);
    frag.appendChild(cards);

    return frag;
  }

  function renderCardSummary(mon) {
    const frag = document.createDocumentFragment();
    if (mon.layout === "guardrails") {
      const alertBar = makeEl("div", "live-alert");
      alertBar.appendChild(makeEl("span", "live-alert__dot"));
      alertBar.appendChild(makeEl("span", "", mon.resultTitle));
      frag.appendChild(alertBar);
    } else {
      frag.appendChild(
        makeEl("p", "live-screen__result-title", mon.resultTitle)
      );
    }

    const list = makeEl("div", "live-rows");
    mon.rows.forEach(([badge, kind, title, detail], idx) => {
      const badgeCls = `live-badge live-badge--${kind}`;
      if (mon.layout === "archive") {
        const row = makeEl("button", "live-row live-row--archive is-clickable");
        row.setAttribute("type", "button");
        const top = makeEl("span", "live-row__archive-top");
        top.appendChild(makeEl("span", "live-row__title", title));
        top.appendChild(makeEl("span", badgeCls, badge));
        row.appendChild(top);
        const sub = makeEl("span", "live-row__archive-top");
        sub.appendChild(makeEl("span", "live-row__detail", detail));
        sub.appendChild(makeEl("span", "live-row-chevron", "\u203a"));
        row.appendChild(sub);
        row.addEventListener("click", () => enterRowDetail(idx));
        list.appendChild(row);
      } else {
        const row = makeEl("button", "live-row is-clickable");
        row.setAttribute("type", "button");
        row.appendChild(makeEl("span", badgeCls, badge));
        const contentCls = mon.layout === "guardrails"
          ? "live-row__content live-row__content--inline"
          : "live-row__content";
        const content = makeEl("span", contentCls);
        const titleTxt = mon.layout === "guardrails" ? `${title}:` : title;
        content.appendChild(makeEl("span", "live-row__title", titleTxt));
        content.appendChild(makeEl("span", "live-row__detail", detail));
        row.appendChild(content);
        row.appendChild(makeEl("span", "live-row-chevron", "\u203a"));
        row.addEventListener("click", () => enterRowDetail(idx));
        list.appendChild(row);
      }
    });
    frag.appendChild(list);

    const banner = makeEl("div", "live-summary-banner");
    banner.appendChild(
      makeEl("span", "live-summary-banner__label", mon.summaryLabel)
    );
    banner.appendChild(
      makeEl("span", "live-summary-banner__text", mon.summaryText)
    );
    frag.appendChild(banner);
    return frag;
  }

  function buildPopoverContent(anchor) {
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    if (!lsPopoverEyebrow || !lsPopoverList) return;
    lsPopoverList.innerHTML = "";
    const isPrivacy = anchor === "privacy-bottom-left";
    lsPopoverEyebrow.textContent = isPrivacy
      ? "PRIVACY & DATA SOVEREIGNTY"
      : "CONNECTED LOCAL WORKSPACE";
    const items = isPrivacy
      ? [
          ["Network", "Zero cloud \u00b7 Zero external connections"],
          ["Hardware", "Client-owned on-site workstation"],
          [
            "Compliance",
            "UK GDPR, Legal Privilege & Caldicott aligned"
          ],
          ["Safeguard", "Read-only files \u00b7 Human sign-off required"]
        ]
      : [
          ["Active Index", mon.statusIndex],
          ["Storage", "Read-only local office share (files untouched)"],
          ["Safeguard", "Drafts staged locally \u00b7 Sign-off required"],
          ["Network", "Air-gapped \u00b7 Zero external connections"]
        ];
    items.forEach(([dtTxt, ddTxt]) => {
      const row = makeEl("div", "live-screen__popover-row");
      row.appendChild(makeEl("dt", "", dtTxt));
      row.appendChild(makeEl("dd", "", ddTxt));
      lsPopoverList.appendChild(row);
    });
  }

  function setPopoverAnchor(anchor, triggerEl, restoreFocus) {
    if (!lsStatusPopover) return;
    const isOpen = anchor !== "none";
    const prevTrigger = lsState.popoverTrigger;
    lsState.popoverAnchor = anchor;
    lsState.popoverTrigger = isOpen ? triggerEl || null : null;

    lsStatusPopover.classList.toggle(
      "is-anchor-top-right",
      anchor === "status-top-right"
    );
    lsStatusPopover.classList.toggle(
      "is-anchor-bottom-left",
      anchor === "privacy-bottom-left"
    );
    if (isOpen) buildPopoverContent(anchor);
    lsStatusPopover.hidden = !isOpen;

    if (lsStatusBtn) {
      lsStatusBtn.setAttribute(
        "aria-expanded",
        anchor === "status-top-right" ? "true" : "false"
      );
    }
    if (lsPrivacyBtn) {
      lsPrivacyBtn.setAttribute(
        "aria-expanded",
        anchor === "privacy-bottom-left" ? "true" : "false"
      );
    }
    if (!isOpen && restoreFocus && prevTrigger) {
      prevTrigger.focus();
    }
  }

  function setActiveRecent(idx) {
    lsState.activeRecentIdx = idx;
    if (!lsRecents) return;
    lsRecents.querySelectorAll("[data-recent-idx]").forEach((btn) => {
      const btnIdx = parseInt(btn.getAttribute("data-recent-idx"), 10);
      const active = btnIdx === idx;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-current", active ? "true" : "false");
    });
  }

  function setNewButtonsActive(active) {
    const val = active ? "true" : "false";
    if (lsNewBtn) {
      lsNewBtn.classList.toggle("is-active", active);
      lsNewBtn.setAttribute("aria-pressed", val);
    }
    if (lsMobileNewBtn) {
      lsMobileNewBtn.classList.toggle("is-active", active);
      lsMobileNewBtn.setAttribute("aria-pressed", val);
    }
  }

  function renderThreadChips(labelText, chipDefs) {
    if (lsThreadActionsLabel) lsThreadActionsLabel.textContent = labelText;
    if (!lsThreadChips) return;
    lsThreadChips.innerHTML = "";
    chipDefs.forEach((def) => {
      const cls = def.active
        ? "live-screen__chip is-active"
        : "live-screen__chip";
      const btn = makeEl("button", cls);
      btn.setAttribute("type", "button");
      btn.setAttribute("aria-pressed", def.active ? "true" : "false");
      btn.appendChild(makeEl("span", "live-screen__chip-label", def.label));
      btn.appendChild(makeEl("span", "live-screen__chip-arrow", "\u2192"));
      btn.addEventListener("click", def.onClick);
      lsThreadChips.appendChild(btn);
    });
  }

  function renderThreadResponse(opts) {
    clearThinkingTimer();
    setPopoverAnchor("none", null, false);
    if (lsSummaryView) lsSummaryView.hidden = true;
    if (lsNewView) lsNewView.hidden = true;
    if (lsThreadView) lsThreadView.hidden = false;
    setNewButtonsActive(false);

    if (lsLocalTag) {
      lsLocalTag.textContent = opts.tag || "LOCAL RESPONSE \u00b7 ZERO CLOUD";
    }
    if (lsBackBtn) {
      lsBackBtn.textContent = opts.backLabel || "\u2190 Back to summary";
    }
    if (lsActiveQ) lsActiveQ.textContent = opts.queryText;
    renderThreadChips(opts.actionsLabel, opts.actions);
    if (lsBody) lsBody.scrollTop = 0;

    const finish = () => {
      lsState.isThinking = false;
      thinkingTimer = null;
      if (lsThinking) lsThinking.hidden = true;
      if (lsAnswerTitle) lsAnswerTitle.textContent = opts.title;
      if (lsAnswerBody) lsAnswerBody.textContent = opts.body;
      if (lsAnswerSource) lsAnswerSource.textContent = opts.source;
      if (lsAnswerCard) lsAnswerCard.hidden = false;
    };

    if (opts.delayMs > 0) {
      lsState.isThinking = true;
      if (lsThinkingLabel) {
        lsThinkingLabel.textContent =
          opts.thinkingText || "Reading local files";
      }
      if (lsThinking) lsThinking.hidden = false;
      if (lsAnswerCard) lsAnswerCard.hidden = true;
      thinkingTimer = window.setTimeout(finish, opts.delayMs);
    } else {
      finish();
    }
  }

  function enterSummary() {
    clearThinkingTimer();
    lsState.view = "SUMMARY";
    lsState.activeFollowupIdx = -1;
    lsState.isThinking = false;
    setPopoverAnchor("none", null, false);
    setActiveRecent(0);
    setNewButtonsActive(false);
    if (lsSummaryView) lsSummaryView.hidden = false;
    if (lsThreadView) lsThreadView.hidden = true;
    if (lsNewView) lsNewView.hidden = true;
    if (lsThinking) lsThinking.hidden = true;
    if (lsAnswerCard) lsAnswerCard.hidden = true;
    lsSummaryChips.forEach((chip) => {
      chip.classList.remove("is-active");
      chip.setAttribute("aria-pressed", "false");
    });
    syncComposerChrome();
    if (lsBody) lsBody.scrollTop = 0;
  }

  function enterRowDetail(rowIdx) {
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    const cfg = BRIDGE_SCENES[currentScene.id] ||
      BRIDGE_SCENES["city-office"];
    const detail = mon.rowDetails && mon.rowDetails[rowIdx];
    if (!detail) return;
    lsState.view = "ROW_DETAIL";
    lsState.activeFollowupIdx = -1;
    setActiveRecent(0);
    syncComposerChrome();

    const actions = [];
    if (typeof detail.nextPromptIdx === "number" &&
        cfg.prompts[detail.nextPromptIdx]) {
      const pIdx = detail.nextPromptIdx;
      actions.push({
        label: cfg.prompts[pIdx].label,
        active: false,
        onClick: () => enterFollowup(pIdx)
      });
    }
    if (typeof detail.nextRecentIdx === "number" &&
        mon.recents[detail.nextRecentIdx]) {
      const rIdx = detail.nextRecentIdx;
      actions.push({
        label: `Open ${mon.recents[rIdx][0]}`,
        active: false,
        onClick: () => enterRecentThread(rIdx)
      });
    }
    actions.push({
      label: "Return to full summary",
      active: false,
      onClick: enterSummary
    });

    renderThreadResponse({
      tag: "SOURCE CITATION \u00b7 ZERO CLOUD",
      backLabel: "\u2190 Back to summary",
      queryText: detail.query,
      title: detail.title,
      body: detail.body,
      source: detail.source,
      delayMs: 200,
      thinkingText: "Reading local files",
      actionsLabel: "NEXT ACTIONS FOR THIS ITEM",
      actions
    });
  }

  function enterFollowup(idx) {
    if (
      lsState.view === "FOLLOWUP_THREAD" &&
      lsState.activeFollowupIdx === idx &&
      !lsState.isThinking
    ) {
      return;
    }
    const cfg =
      BRIDGE_SCENES[currentScene.id] || BRIDGE_SCENES["city-office"];
    const prompt = cfg.prompts[idx] || cfg.prompts[0];
    if (!prompt) return;

    lsState.view = "FOLLOWUP_THREAD";
    lsState.activeFollowupIdx = idx;
    setActiveRecent(0);
    syncComposerChrome();

    lsSummaryChips.forEach((chip) => {
      const chipIdx = parseInt(chip.getAttribute("data-live-followup"), 10);
      const active = chipIdx === idx;
      chip.classList.toggle("is-active", active);
      chip.setAttribute("aria-pressed", active ? "true" : "false");
    });

    const actions = cfg.prompts.map((p, i) => ({
      label: p.label,
      active: i === idx,
      onClick: () => enterFollowup(i)
    }));

    renderThreadResponse({
      tag: "LOCAL RESPONSE \u00b7 ZERO CLOUD",
      backLabel: "\u2190 Back to summary",
      queryText: prompt.label,
      title: prompt.title,
      body: prompt.body,
      source: prompt.source,
      delayMs: 320,
      thinkingText: "Reading local files",
      actionsLabel: "RELATED FOLLOW-UPS",
      actions
    });
    showBridgePrompt(idx);
  }

  function enterRecentThread(idx) {
    if (idx === 0) {
      enterSummary();
      return;
    }
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    const cfg = BRIDGE_SCENES[currentScene.id] ||
      BRIDGE_SCENES["city-office"];
    const thread = mon.recentThreads && mon.recentThreads[idx - 1];
    if (!thread) return;

    lsState.view = "RECENT_THREAD";
    lsState.activeFollowupIdx = -1;
    setActiveRecent(idx);
    syncComposerChrome();

    const actions = [
      {
        label: `Return to ${mon.recents[0][0]}`,
        active: false,
        onClick: enterSummary
      }
    ];
    if (typeof thread.relatedPromptIdx === "number" &&
        cfg.prompts[thread.relatedPromptIdx]) {
      const pIdx = thread.relatedPromptIdx;
      actions.push({
        label: cfg.prompts[pIdx].label,
        active: false,
        onClick: () => enterFollowup(pIdx)
      });
    }
    if (typeof thread.relatedRecentIdx === "number" &&
        mon.recents[thread.relatedRecentIdx]) {
      const rIdx = thread.relatedRecentIdx;
      actions.push({
        label: `Open ${mon.recents[rIdx][0]}`,
        active: false,
        onClick: () => enterRecentThread(rIdx)
      });
    }

    renderThreadResponse({
      tag: "SAVED LOCAL THREAD \u00b7 ZERO CLOUD",
      backLabel: "\u2190 Back to live summary",
      queryText: thread.query,
      title: thread.title,
      body: thread.body,
      source: thread.source,
      delayMs: 0,
      actionsLabel: "RELATED IN THIS WORKSPACE",
      actions
    });
  }

  function enterNewChat() {
    clearThinkingTimer();
    lsState.view = "NEW_CHAT";
    lsState.activeFollowupIdx = -1;
    lsState.isThinking = false;
    setPopoverAnchor("none", null, false);
    setActiveRecent(-1);
    setNewButtonsActive(true);
    if (lsSummaryView) lsSummaryView.hidden = true;
    if (lsThreadView) lsThreadView.hidden = true;
    if (lsNewView) lsNewView.hidden = false;
    syncComposerChrome();
    if (lsBody) lsBody.scrollTop = 0;
    if (lsInput) lsInput.focus();
  }

  function matchKeywords(queryLower, words, keywords) {
    let score = 0;
    (keywords || []).forEach((kw) => {
      if (kw.includes(" ")) {
        if (queryLower.includes(kw)) score += 3;
      } else if (words.has(kw)) {
        score += 3;
      }
    });
    return score;
  }

  function scoreTokens(tokens, text, weight) {
    const hay = text.toLowerCase();
    let score = 0;
    tokens.forEach((tok) => {
      const re = new RegExp(`\\b${tok.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`);
      if (re.test(hay)) score += weight;
    });
    return score;
  }

  function renderPracticeIntent(intentIdx, queryText) {
    const intent = PRACTICE_INTENTS[intentIdx];
    if (!intent) return;
    lsState.view = "CUSTOM_RESPONSE";
    lsState.activeFollowupIdx = -1;
    setActiveRecent(-1);
    syncComposerChrome();

    const actions = [];
    PRACTICE_INTENTS.forEach((item, i) => {
      if (i !== intentIdx && actions.length < 2) {
        actions.push({
          label: item.chipLabel,
          active: false,
          onClick: () => renderPracticeIntent(i, item.chipLabel)
        });
      }
    });
    actions.push({
      label: "Return to office preview",
      active: false,
      onClick: enterSummary
    });

    renderThreadResponse({
      tag: "HEATH & CITY \u00b7 PRACTICE OVERVIEW",
      backLabel: "\u2190 Back to summary",
      queryText,
      title: intent.title,
      body: intent.body,
      source: intent.source,
      delayMs: 180,
      thinkingText: "Checking practice details",
      actionsLabel: "COMMON PRACTICE QUESTIONS",
      actions
    });
  }

  function handleComposerSubmit(rawText) {
    const trimmed = rawText.trim();
    if (!trimmed) {
      if (lsInput) lsInput.focus();
      return;
    }
    const cfg =
      BRIDGE_SCENES[currentScene.id] || BRIDGE_SCENES["city-office"];
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    const qLower = trimmed.toLowerCase();
    const rawWords = qLower
      .replace(/[^a-z0-9\s-]/g, " ")
      .split(/\s+/)
      .filter(Boolean);
    const words = new Set(rawWords);
    const meaningful = rawWords.filter(
      (t) => t.length >= 3 && !STOP_WORDS.has(t)
    );

    // Stage 1: General Heath & City practice questions.
    let bestIntent = -1;
    let bestIntentScore = 0;
    PRACTICE_INTENTS.forEach((item, idx) => {
      const sc = matchKeywords(qLower, words, item.keywords);
      if (sc > bestIntentScore) {
        bestIntentScore = sc;
        bestIntent = idx;
      }
    });
    if (bestIntent >= 0 && bestIntentScore >= 3) {
      renderPracticeIntent(bestIntent, trimmed);
      return;
    }

    // Stage 2: Stop-word-filtered whole-word matcher across current scene.
    let bestHit = null;
    let bestScore = 0;

    (mon.rowDetails || []).forEach((row, idx) => {
      const sc = matchKeywords(qLower, words, row.keywords) +
        scoreTokens(meaningful, row.title, 2) +
        scoreTokens(meaningful, row.body, 1);
      if (sc > bestScore) {
        bestScore = sc;
        bestHit = { kind: "row", idx };
      }
    });

    cfg.prompts.forEach((p, idx) => {
      const sc = scoreTokens(meaningful, `${p.label} ${p.title}`, 2) +
        scoreTokens(meaningful, p.body, 1);
      if (sc > bestScore) {
        bestScore = sc;
        bestHit = { kind: "prompt", idx };
      }
    });

    (mon.recentThreads || []).forEach((t, idx) => {
      const sc = matchKeywords(qLower, words, t.keywords) +
        scoreTokens(meaningful, `${t.query} ${t.title}`, 2) +
        scoreTokens(meaningful, t.body, 1);
      if (sc > bestScore) {
        bestScore = sc;
        bestHit = { kind: "recent", idx: idx + 1 };
      }
    });

    if (bestHit && bestScore >= 2) {
      if (bestHit.kind === "row") {
        const d = mon.rowDetails[bestHit.idx];
        lsState.view = "ROW_DETAIL";
        lsState.activeFollowupIdx = -1;
        setActiveRecent(0);
        syncComposerChrome();
        renderThreadResponse({
          tag: "SOURCE CITATION \u00b7 ZERO CLOUD",
          backLabel: "\u2190 Back to summary",
          queryText: trimmed,
          title: d.title,
          body: d.body,
          source: d.source,
          delayMs: 260,
          thinkingText: "Reading local files",
          actionsLabel: "NEXT ACTIONS FOR THIS ITEM",
          actions: [
            {
              label: cfg.prompts[d.nextPromptIdx || 0].label,
              active: false,
              onClick: () => enterFollowup(d.nextPromptIdx || 0)
            },
            {
              label: "Return to full summary",
              active: false,
              onClick: enterSummary
            }
          ]
        });
        return;
      }
      if (bestHit.kind === "prompt") {
        const p = cfg.prompts[bestHit.idx];
        lsState.view = "FOLLOWUP_THREAD";
        lsState.activeFollowupIdx = bestHit.idx;
        setActiveRecent(0);
        syncComposerChrome();
        renderThreadResponse({
          tag: "LOCAL RESPONSE \u00b7 ZERO CLOUD",
          backLabel: "\u2190 Back to summary",
          queryText: trimmed,
          title: p.title,
          body: p.body,
          source: p.source,
          delayMs: 320,
          thinkingText: "Reading local files",
          actionsLabel: "RELATED FOLLOW-UPS",
          actions: cfg.prompts.map((pr, i) => ({
            label: pr.label,
            active: i === bestHit.idx,
            onClick: () => enterFollowup(i)
          }))
        });
        showBridgePrompt(bestHit.idx);
        return;
      }
      if (bestHit.kind === "recent") {
        const t = mon.recentThreads[bestHit.idx - 1];
        lsState.view = "RECENT_THREAD";
        lsState.activeFollowupIdx = -1;
        setActiveRecent(bestHit.idx);
        syncComposerChrome();
        renderThreadResponse({
          tag: "SAVED LOCAL THREAD \u00b7 ZERO CLOUD",
          backLabel: "\u2190 Back to live summary",
          queryText: trimmed,
          title: t.title,
          body: t.body,
          source: t.source,
          delayMs: 0,
          actionsLabel: "RELATED IN THIS WORKSPACE",
          actions: [
            {
              label: `Return to ${mon.recents[0][0]}`,
              active: false,
              onClick: enterSummary
            }
          ]
        });
        return;
      }
    }

    // Stage 3: Cross-scene hint with one-click switch.
    const cross = CROSS_SCENE_HINTS.find(
      (h) =>
        h.sceneId !== currentScene.id &&
        matchKeywords(qLower, words, h.keywords) >= 3
    );
    lsState.view = "CUSTOM_RESPONSE";
    lsState.activeFollowupIdx = -1;
    setActiveRecent(-1);
    syncComposerChrome();

    if (cross) {
      renderThreadResponse({
        tag: "ANOTHER OFFICE EXAMPLE",
        backLabel: "\u2190 Back to summary",
        queryText: trimmed,
        title: `That topic is featured in ${cross.label}`,
        body:
          `This screen currently previews ${mon.statusIndex}. You can ` +
          `switch directly to the ${cross.label} film to inspect ` +
          `${cross.topic}.`,
        source: "Browser preview \u00b7 Zero data transmitted",
        delayMs: 160,
        thinkingText: "Checking practice examples",
        actionsLabel: "SWITCH OR CONTINUE",
        actions: [
          {
            label: `Switch to ${cross.label}`,
            active: false,
            onClick: () => selectScene(cross.sceneId)
          },
          {
            label: "Return to current summary",
            active: false,
            onClick: enterSummary
          }
        ]
      });
      return;
    }

    // Stage 4: Honest, helpful preview scope fallback.
    renderThreadResponse({
      tag: "BROWSER PREVIEW \u00b7 ZERO CLOUD",
      backLabel: "\u2190 Back to summary",
      queryText: trimmed,
      title: "Browser preview \u2014 synthetic local archive",
      body:
        "This interactive monitor previews synthetic records for " +
        `${mon.statusIndex} directly in your browser. Try asking about ` +
        "a figure or item shown above, or ask about on-site privacy, " +
        "Outlook and Word compatibility, or consultancy fees.",
      source: "Illustrative browser preview \u00b7 Zero data transmitted",
      delayMs: 220,
      thinkingText: "Checking preview scope",
      actionsLabel: "SUGGESTED ENQUIRIES",
      actions: [
        ...cfg.prompts.slice(0, 2).map((p, i) => ({
          label: p.label,
          active: false,
          onClick: () => enterFollowup(i)
        })),
        {
          label: "What does it cost?",
          active: false,
          onClick: () => renderPracticeIntent(2, "What does it cost?")
        }
      ]
    });
  }

  // Populate sidebar, summary content, chips, and footer link for a scene.
  function populateLiveScreen(sceneId) {
    if (!liveScreen) return;
    const cfg = BRIDGE_SCENES[sceneId] || BRIDGE_SCENES["city-office"];
    const mon = MONITOR_SCENES[sceneId] || MONITOR_SCENES["city-office"];

    if (lsRecents) {
      lsRecents.innerHTML = "";
      mon.recents.forEach(([label, active], idx) => {
        const li = makeEl("li");
        const btnCls = active
          ? "live-screen__recent-btn is-active"
          : "live-screen__recent-btn";
        const btn = makeEl("button", btnCls);
        btn.setAttribute("type", "button");
        btn.setAttribute("data-recent-idx", String(idx));
        btn.setAttribute("aria-current", active ? "true" : "false");
        btn.appendChild(makeEl("span", "live-screen__recent-label", label));
        btn.appendChild(
          makeEl("span", "live-screen__recent-chevron", "\u203a")
        );
        btn.addEventListener("click", () => enterRecentThread(idx));
        li.appendChild(btn);
        lsRecents.appendChild(li);
      });
    }
    if (lsRecentCount) lsRecentCount.textContent = String(mon.recents.length);
    if (lsPill) lsPill.textContent = mon.headerPill;
    if (lsQuery) lsQuery.textContent = mon.query;
    if (lsGreeting) lsGreeting.textContent = mon.greeting;
    if (lsGreetingSub) lsGreetingSub.textContent = mon.greetingSub;

    if (lsStarterList) {
      lsStarterList.innerHTML = "";
      const starters = [[mon.query, enterSummary]];
      cfg.prompts.forEach((p, idx) => {
        starters.push([p.label, () => enterFollowup(idx)]);
      });
      starters.forEach(([label, handler]) => {
        const btn = makeEl("button", "live-screen__starter-btn");
        btn.setAttribute("type", "button");
        btn.appendChild(makeEl("span", "", label));
        btn.appendChild(
          makeEl("span", "live-screen__starter-arrow", "\u2192")
        );
        btn.addEventListener("click", handler);
        lsStarterList.appendChild(btn);
      });
    }

    if (lsSummaryContent) {
      lsSummaryContent.innerHTML = "";
      const summaryNode = mon.layout === "table"
        ? renderTableSummary(mon)
        : renderCardSummary(mon);
      lsSummaryContent.appendChild(summaryNode);
    }

    lsSummaryChips.forEach((chip) => {
      const idx = parseInt(chip.getAttribute("data-live-followup"), 10);
      const labelEl = chip.querySelector(".live-screen__chip-label");
      if (labelEl && cfg.prompts[idx]) {
        labelEl.textContent = cfg.prompts[idx].label;
      }
      chip.classList.remove("is-active");
      chip.setAttribute("aria-pressed", "false");
    });

    syncComposerChrome();
  }

  function resetLiveScreenView() {
    enterSummary();
  }

  function hideLiveScreen() {
    if (!liveScreen) return;
    clearThinkingTimer();
    setPopoverAnchor("none", null, false);
    if (lsInput) lsInput.value = "";
    syncSendButtonState();
    liveScreen.classList.remove("is-visible", "is-awake");
    liveScreen.hidden = true;
    enterSummary();
  }

  function showLiveScreen() {
    if (!liveScreen || posterFallbackActive) return;
    positionLiveScreen();
    enterSummary();
    liveScreen.hidden = false;
    liveScreen.classList.remove("is-visible", "is-awake");
    void liveScreen.offsetWidth;
    window.requestAnimationFrame(() => {
      if (!video.ended || posterFallbackActive) return;
      liveScreen.classList.add("is-visible", "is-awake");
    });
  }

  function syncEndState() {
    const isEnded = Boolean(video.ended);
    if (exploreCue && exploreCueLabel) {
      exploreCue.classList.toggle("is-continue", isEnded);
      exploreCueLabel.textContent = isEnded
        ? "Continue this conversation"
        : "Explore Heath & City";
    }
    if (isEnded && !posterFallbackActive) {
      showLiveScreen();
    } else {
      hideLiveScreen();
    }
  }

  lsSummaryChips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const idx = parseInt(chip.getAttribute("data-live-followup"), 10);
      if (!isNaN(idx)) enterFollowup(idx);
    });
  });

  if (lsBackBtn) lsBackBtn.addEventListener("click", enterSummary);
  if (lsNewBackBtn) lsNewBackBtn.addEventListener("click", enterSummary);
  if (lsNewBtn) lsNewBtn.addEventListener("click", enterNewChat);
  if (lsMobileNewBtn) lsMobileNewBtn.addEventListener("click", enterNewChat);

  if (lsStatusBtn) {
    lsStatusBtn.addEventListener("click", (event) => {
      event.stopPropagation();
      const next = lsState.popoverAnchor === "status-top-right"
        ? "none"
        : "status-top-right";
      setPopoverAnchor(next, lsStatusBtn, false);
    });
  }
  if (lsPrivacyBtn) {
    lsPrivacyBtn.addEventListener("click", (event) => {
      event.stopPropagation();
      const next = lsState.popoverAnchor === "privacy-bottom-left"
        ? "none"
        : "privacy-bottom-left";
      setPopoverAnchor(next, lsPrivacyBtn, false);
    });
  }
  if (lsStatusClose) {
    lsStatusClose.addEventListener("click", () => {
      setPopoverAnchor("none", null, true);
    });
  }

  document.addEventListener("click", (event) => {
    if (lsState.popoverAnchor === "none") return;
    if (lsStatusPopover && lsStatusPopover.contains(event.target)) return;
    if (lsStatusBtn && lsStatusBtn.contains(event.target)) return;
    if (lsPrivacyBtn && lsPrivacyBtn.contains(event.target)) return;
    setPopoverAnchor("none", null, false);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && lsState.popoverAnchor !== "none") {
      setPopoverAnchor("none", null, true);
    }
  });

  if (lsInput) {
    lsInput.addEventListener("input", syncSendButtonState);
  }
  if (lsComposer) {
    lsComposer.addEventListener("submit", (event) => {
      event.preventDefault();
      const val = lsInput ? lsInput.value : "";
      if (!val.trim()) {
        if (lsInput) lsInput.focus();
        return;
      }
      if (lsInput) lsInput.value = "";
      syncSendButtonState();
      handleComposerSubmit(val);
    });
  }

  window.addEventListener("resize", () => {
    if (liveScreen && !liveScreen.hidden) {
      if (portraitMq.matches && lsState.popoverAnchor === "privacy-bottom-left") {
        setPopoverAnchor("none", null, false);
      }
      positionLiveScreen();
      syncComposerChrome();
    }
  });

  function revealVideo() {
    stopPosterHeadlineCycle();
    video.classList.add("is-ready");
  }

  function fallbackToPoster() {
    posterFallbackActive = true;
    hideLiveScreen();
    video.style.display = "none";
    if (pauseBtn) pauseBtn.hidden = true;
    startPosterHeadlineCycle();
  }

  video.addEventListener("play", () => {
    stopPosterHeadlineCycle();
    syncHeadline(video.currentTime, false);
    syncEndState();
    syncButtonUI();
  });
  video.addEventListener("playing", () => {
    revealVideo();
    syncHeadline(video.currentTime, Boolean(video.ended));
    syncEndState();
    syncButtonUI();
  });
  video.addEventListener("pause", syncButtonUI);
  video.addEventListener("seeked", () => {
    syncHeadline(video.currentTime, Boolean(video.ended));
    syncEndState();
  });
  video.addEventListener("ended", () => {
    syncHeadline(video.currentTime, true);
    syncEndState();
    syncButtonUI();
  });
  video.addEventListener("timeupdate", () => {
    if (video.currentTime > 0) {
      revealVideo();
    }
    syncHeadline(video.currentTime, Boolean(video.ended));
  });

  const playAttempt = video.play();
  if (playAttempt && typeof playAttempt.catch === "function") {
    playAttempt
      .then(() => {
        if (userPaused) video.pause();
        syncButtonUI();
      })
      .catch(() => {
        fallbackToPoster();
      });
  }

  if (pauseBtn) {
    pauseBtn.addEventListener("click", () => {
      if (video.ended) {
        userPaused = false;
        posterFallbackActive = false;
        hideLiveScreen();
        video.currentTime = 0;
        video.play().catch(fallbackToPoster);
        syncHeadline(0, false);
        syncEndState();
      } else if (video.paused) {
        userPaused = false;
        video.play().catch(fallbackToPoster);
      } else {
        userPaused = true;
        video.pause();
      }
      syncButtonUI();
    });
  }

  // Pause decoding automatically once covered by the rising Warm Paper sheet.
  // Sticky #cinema-top stays intersecting in IntersectionObserver, so check
  // the sheet position relative to the docked header instead.
  const sheet = document.querySelector(".warm-paper-sheet");
  const header = document.querySelector(".site-header");
  let ticking = false;
  function isOpenerCovered() {
    if (!sheet) return false;
    const headerH = header ? header.offsetHeight : 0;
    return sheet.getBoundingClientRect().top <= headerH + 16;
  }
  function updatePlaybackVisibility() {
    ticking = false;
    if (!sheet) return;
    if (isOpenerCovered()) {
      if (!video.paused) video.pause();
    } else if (!userPaused && !video.ended && video.paused) {
      video.play().catch(() => {});
    }
    syncButtonUI();
  }
  window.addEventListener(
    "scroll",
    () => {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updatePlaybackVisibility);
      }
    },
    { passive: true }
  );
  updatePlaybackVisibility();

  // Swap MP4 source on orientation change across the portrait breakpoint.
  let activeSrc = "";
  function updateSourceForViewport() {
    const nextSrc = portraitMq.matches
      ? currentScene.mobileVideo
      : currentScene.desktopVideo;
    if (activeSrc && activeSrc !== nextSrc) {
      const wasEnded = Boolean(video.ended);
      video.src = nextSrc;
      video.load();
      if (!userPaused && !wasEnded) {
        video.play().catch(() => {});
      }
    }
    activeSrc = nextSrc;
    if (liveScreen && !liveScreen.hidden) {
      if (portraitMq.matches && lsState.popoverAnchor === "privacy-bottom-left") {
        setPopoverAnchor("none", null, false);
      }
      positionLiveScreen();
      syncComposerChrome();
    }
  }
  activeSrc = portraitMq.matches
    ? currentScene.mobileVideo
    : currentScene.desktopVideo;
  if (typeof portraitMq.addEventListener === "function") {
    portraitMq.addEventListener("change", updateSourceForViewport);
  }

  // Switch scenes solely on explicit user click; never auto-advance.
  function selectScene(sceneId, opts = {}) {
    const fromBridge = Boolean(opts.fromBridge);
    if (sceneId === currentScene.id) {
      if (!fromBridge && video.ended) {
        posterFallbackActive = false;
        hideLiveScreen();
        video.currentTime = 0;
        userPaused = false;
        video.play().catch(fallbackToPoster);
        syncHeadline(0, false);
        syncEndState();
        syncButtonUI();
      }
      return;
    }

    const next = allScenes.find((item) => item.id === sceneId);
    if (!next) return;

    currentScene = next;
    window.__HC_HERO_SCENE = next;
    posterFallbackActive = false;
    hideLiveScreen();
    try {
      sessionStorage.setItem("hc_last_hero_scene", next.id);
    } catch (_e) {}

    // 1. Update fallback poster image for the selected scene.
    const posterSrc = opener.querySelector(".cinema-opener__poster source");
    const posterImg = opener.querySelector(".cinema-opener__poster img");
    if (posterSrc && next.mobilePoster) {
      posterSrc.setAttribute("srcset", next.mobilePoster);
    }
    if (posterImg) {
      if (next.desktopPoster) posterImg.setAttribute("src", next.desktopPoster);
      if (next.alt) posterImg.setAttribute("alt", next.alt);
    }

    // 2. Update both <source> elements and load the active viewport cut.
    const videoSources = video.querySelectorAll("source");
    if (videoSources[0]) videoSources[0].setAttribute("src", next.mobileVideo);
    if (videoSources[1]) videoSources[1].setAttribute("src", next.desktopVideo);
    const nextSrc = portraitMq.matches ? next.mobileVideo : next.desktopVideo;
    video.src = nextSrc;
    activeSrc = nextSrc;
    video.classList.remove("is-ready");
    userPaused = false;
    video.style.display = "";
    if (pauseBtn) pauseBtn.hidden = false;
    video.load();

    // Only auto-play when the opener is visible (not hidden below header).
    if (!fromBridge || !isOpenerCovered()) {
      const nextPlay = video.play();
      if (nextPlay && typeof nextPlay.catch === "function") {
        nextPlay
          .then(() => {
            if (userPaused) video.pause();
            syncButtonUI();
          })
          .catch(fallbackToPoster);
      }
    }

    // 3. Synchronise pills, headline, live screen, and follow-up bridge.
    syncSceneButtons(next.id);
    populateLiveScreen(next.id);
    syncHeadline(0, false);
    syncEndState();
    syncButtonUI();
    updateFollowupBridge(next.id);
  }

  onExternalSceneSelect = (sceneId) => {
    selectScene(sceneId, { fromBridge: true });
  };

  sceneBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const targetId = btn.getAttribute("data-scene-select");
      if (targetId) selectScene(targetId);
    });
  });

  syncSceneButtons(currentScene.id);
  populateLiveScreen(currentScene.id);
  syncHeadline(0, false);
  syncEndState();
  syncButtonUI();
}

/**
 * Exact mobile inner card box inside 540x960 portrait videos across scenes.
 */
const MOBILE_CARD_BOX = Object.freeze([12, 82, 528, 868]);

/**
 * Common English stop-words excluded from local composer keyword matching.
 */
const STOP_WORDS = new Set([
  "the", "and", "for", "with", "that", "this", "from", "are", "was",
  "were", "have", "has", "had", "not", "but", "can", "could", "will",
  "would", "should", "what", "which", "who", "when", "where", "why",
  "how", "does", "did", "about", "our", "your", "their", "into", "over",
  "more", "some", "any", "all", "its", "out", "you", "they", "them",
  "been", "being", "than", "then", "also", "just", "only", "much"
]);

/**
 * High-precision practice overview intents answered directly in the monitor.
 */
const PRACTICE_INTENTS = Object.freeze([
  {
    chipLabel: "Does any data leave my office?",
    keywords: [
      "leave", "cloud", "privacy", "private", "air-gap", "airgap",
      "gdpr", "caldicott", "privilege", "openai", "chatgpt", "copilot",
      "security", "confidential", "offline", "upload", "server"
    ],
    title: "Nothing leaves your office",
    body:
      "Client, patient, and fund records are never uploaded to public " +
      "AI tools or external cloud servers. Everything runs on dedicated " +
      "hardware owned by your practice behind an air-gapped barrier, " +
      "preserving Legal Professional Privilege, Caldicott governance, " +
      "and United Kingdom General Data Protection Regulation (UK GDPR).",
    source: "Heath & City architecture \u00b7 UK GDPR DPA & NDA available"
  },
  {
    chipLabel: "Does it work with Outlook & Word?",
    keywords: [
      "outlook", "word", "excel", "microsoft", "365", "train",
      "retrain", "software", "integrate", "integration", "workflow"
    ],
    title: "Works quietly alongside Outlook, Word and Excel",
    body:
      "Your team keeps using Outlook, Excel, Word, and existing local " +
      "PDF folders as normal \u2014 no new package to learn and zero " +
      "staff retraining. The workstation reads from a read-only local " +
      "office share and stages drafts in familiar formats for review.",
    source: "Read-only local integration \u00b7 Zero staff retraining"
  },
  {
    chipLabel: "What does it cost?",
    keywords: [
      "cost", "price", "pricing", "subscription", "monthly",
      "hardware", "buy", "budget", "invest", "expensive", "quote"
    ],
    title: "Typical consultancy & client-owned hardware",
    body:
      "A typical initial private email classification and daily triage " +
      "system is \u00a35,000 to \u00a310,000 in consultancy fees, with " +
      "no monthly subscription fees. Your practice purchases the compact " +
      "workstation directly from a UK supplier in its own name, owning " +
      "the hardware outright from day one.",
    source: "Heath & City pricing guide \u00b7 Direct principal consultancy"
  },
  {
    chipLabel: "How does installation work?",
    keywords: [
      "install", "installation", "timeline", "setup", "start",
      "process", "handover", "visit", "person", "deploy", "how long"
    ],
    title: "Designed and installed in person in London",
    body:
      "Every build starts with an informal 20-minute meeting at your " +
      "London office with founder Neville Bryce to map your folders, " +
      "inbox rules, and compliance boundaries. Discovery, setup, testing, " +
      "and handover are completed directly in person.",
    source: "NW3 \u00b7 NW6 \u00b7 NW8 \u00b7 NW11 \u00b7 N6 & The City"
  },
  {
    chipLabel: "Can it send anything automatically?",
    keywords: [
      "send", "automatic", "automatically", "approve", "approval",
      "sign-off", "hallucinate", "hallucination", "accurate",
      "accuracy", "verify", "advice", "mistake", "safe"
    ],
    title: "Nothing is sent without your approval",
    body:
      "Every answer cites the exact local file, page, or clause so you " +
      "can verify it in seconds, and every email or letter is staged " +
      "strictly as a draft requiring human sign-off. We provide " +
      "technology services only \u2014 never legal, medical, or tax advice.",
    source: "Human sign-off gate \u00b7 Verbatim local citations"
  },
  {
    chipLabel: "Who do you work with?",
    keywords: [
      "barrister", "chambers", "solicitor", "surgeon", "doctor",
      "family office", "accountant", "estate agent", "gallery",
      "neville", "experience", "credentials"
    ],
    title: "Built for boutique London professional practices",
    body:
      "Led by Neville Bryce (17+ years building financial systems at " +
      "Bank of America Merrill Lynch, Nomura, Citigroup, Instinet, and " +
      "Exegy), Heath & City serves barristers and King's Counsel, " +
      "family offices, Harley Street consultants, brokers, and galleries.",
    source: "Heath & City Technology Hampstead \u00b7 NW11"
  },
  {
    chipLabel: "How do we book a coffee?",
    keywords: [
      "book", "coffee", "contact", "phone", "telephone", "call",
      "meet", "meeting", "speak"
    ],
    title: "Arrange a 20-minute coffee in London",
    body:
      "Call our direct line on 020 4520 9114, email " +
      "contactus@heathandcity.com, or scroll down to book an informal " +
      "20-minute coffee in Hampstead, North West London, Harley Street, " +
      "or The City.",
    source: "Direct line: 020 4520 9114 \u00b7 In person across London"
  }
]);

/**
 * Cross-scene keywords allowing the composer to offer a one-click switch.
 */
const CROSS_SCENE_HINTS = Object.freeze([
  {
    sceneId: "city-office",
    label: "Accounts & FX",
    topic: "multi-currency invoicing and foreign-exchange reconciliation",
    keywords: ["caledonian", "revenue", "invoice", "nok", "fx", "currency"]
  },
  {
    sceneId: "canary-wharf-night",
    label: "Payment Fraud",
    topic: "lookalike domain and payment-change fraud checks",
    keywords: ["fraud", "thames", "maritime", "lookalike", "sort code", "phishing"]
  },
  {
    sceneId: "hampstead-garden",
    label: "Lease Archive",
    topic: "cited NW3 commercial lease break clauses and rent reviews",
    keywords: ["lease", "leases", "break clause", "nw3", "fitzjohns", "dilapidations"]
  },
  {
    sceneId: "mayfair-evening",
    label: "8am Briefing",
    topic: "overnight priority briefings and trust liquidity checks",
    keywords: ["briefing", "trust", "nordic", "willow", "belsize gallery"]
  },
  {
    sceneId: "harley-street-clinic",
    label: "Harley St Clinic",
    topic: "medico-legal bundles, insurer shortfalls, and clinic letters",
    keywords: ["part 35", "mri", "opcs", "bramwell", "macleod", "clinic", "theatre"]
  }
]);

/**
 * Per-scene monitor coordinates (1440x810 desktop space), row drill-downs,
 * and initial Warm Paper UI summary state matching each hero video.
 */
const MONITOR_SCENES = Object.freeze({
  "city-office": {
    deskBox: [251.6, 141.8, 1188.4, 668.2],
    headerPill: "Local Ledger Connected",
    recents: [
      ["Caledonian North Sea", true],
      ["Q4 Currency Exposure", false],
      ["2025/26 Invoice Ledger", false],
      ["Renewal Fee Summary", false],
      ["Audit Pack Citations", false]
    ],
    query:
      "What was our revenue from Caledonian North Sea Exploration Ltd?",
    layout: "table",
    resultTitle:
      "Revenue from Caledonian North Sea Exploration Ltd " +
      "(FY 2025/26 \u00b7 14 invoices):",
    tableRows: [
      ["USD ($)", "$1,420,000", "0.7880", "\u00a31,118,960"],
      ["EUR (\u20ac)", "\u20ac685,000", "0.8520", "\u00a3583,620"],
      ["NOK (kr)", "kr 4,900,000", "0.0742", "\u00a3363,580"],
      ["GBP (\u00a3)", "\u00a3412,500", "1.0000", "\u00a3412,500"]
    ],
    rowDetails: [
      {
        query: "Inspect USD ($) invoices \u2014 $1,420,000 (\u00a31,118,960)",
        title: "USD billings: 5 invoices \u00b7 45.1% of revenue",
        body:
          "Five offshore subsea and rig advisory invoices totalled " +
          "$1,420,000 at a weighted rate of 0.7880 (\u00a31,118,960). " +
          "Average settlement was 33 days; gross margin eased 2.8 " +
          "percentage points after Sterling strengthened in Q3.",
        source: "Cited: Inv_CNS_01 to 05 (USD) \u00b7 Local ledger",
        keywords: ["usd", "dollar", "dollars", "rig", "subsea"],
        nextPromptIdx: 0,
        nextRecentIdx: 1
      },
      {
        query: "Inspect EUR (\u20ac) invoices \u2014 \u20ac685,000 (\u00a3583,620)",
        title: "EUR billings: 4 invoices \u00b7 23.5% of revenue",
        body:
          "Four continental-shelf charter advisory invoices totalled " +
          "\u20ac685,000 at a weighted rate of 0.8520 (\u00a3583,620). " +
          "Gross margin held at 58.4% with 27-day average settlement; " +
          "partially offsets your Euro supplier outgoings.",
        source: "Cited: Inv_CNS_06 to 09 (EUR) \u00b7 Local ledger",
        keywords: ["eur", "euro", "euros", "charter"],
        nextPromptIdx: 1,
        nextRecentIdx: 2
      },
      {
        query: "Inspect NOK (kr) invoices \u2014 kr 4,900,000 (\u00a3363,580)",
        title: "NOK billings: 2 invoices \u00b7 14.7% of revenue",
        body:
          "Two Stavanger joint-venture technical audits totalled " +
          "kr 4,900,000 at a weighted rate of 0.0742 (\u00a3363,580). " +
          "Norwegian Krone receivables carried the longest settlement " +
          "window in the ledger at 49 days.",
        source: "Cited: Inv_CNS_10 to 11 (NOK) \u00b7 Local ledger",
        keywords: ["nok", "krone", "stavanger", "norway", "49"],
        nextPromptIdx: 1,
        nextRecentIdx: 2
      },
      {
        query: "Inspect GBP (\u00a3) invoices \u2014 \u00a3412,500",
        title: "GBP billings: 3 invoices \u00b7 16.6% of revenue",
        body:
          "Three onshore London and Aberdeen retainer invoices totalled " +
          "\u00a3412,500 with zero Foreign Exchange (FX) conversion " +
          "variance, the highest gross margin (61.2%), and the fastest " +
          "settlement at 21 days.",
        source: "Cited: Inv_CNS_12 to 14 (GBP) \u00b7 Local ledger",
        keywords: ["gbp", "sterling", "pound", "aberdeen", "onshore"],
        nextPromptIdx: 2,
        nextRecentIdx: 3
      }
    ],
    totalLabel: "Total Revenue (converted to GBP)",
    totalValue: "\u00a32,478,660",
    greeting: "Good morning. Ask anything across your office records.",
    greetingSub:
      "Invoices, shared emails, statements and archives indexed locally.",
    placeholderDone:
      "Ask about USD/NOK rows, exposure, or pricing...",
    statusIndex: "14 invoices & currency ledger (FY 2025/26)",
    recentThreads: [
      {
        query: "Show Q4 currency exposure concentration",
        title: "Q4 foreign-currency concentration memo",
        body:
          "USD and EUR accounted for 68.7% of FY 2025/26 billings " +
          "(\u00a31,702,580 of \u00a32,478,660), peaking in Q4 during " +
          "North Sea charter renewals. A 4% quarterly collar keeps " +
          "budget variance within \u00a362,000.",
        source: "Derived from Q4 FX ledger \u00b7 Illustrative",
        keywords: ["concentration", "collar", "q4"],
        relatedPromptIdx: 0,
        relatedRecentIdx: 2
      },
      {
        query: "Reconcile the 2025/26 invoice ledger",
        title: "14 invoices reconciled to \u00a32,478,660",
        body:
          "All 14 issued invoices (5 USD, 4 EUR, 2 NOK, 3 GBP) match " +
          "bank receipts with zero duplicate entries or missing Value " +
          "Added Tax (VAT) references. Weighted settlement is 31 days.",
        source: "Local Excel & PDF invoice pack \u00b7 Zero cloud",
        keywords: ["reconcile", "vat", "receipts", "duplicate"],
        relatedPromptIdx: 1,
        relatedRecentIdx: 4
      },
      {
        query: "Show prior-year fee schedule & renewal terms",
        title: "FY 2025/26 retainer schedule vs prior year",
        body:
          "Retainers rose 4.2% against FY 2024/25 with blended offshore " +
          "day rates held steady. Next commercial review opens 60 days " +
          "ahead of the September renewal, with an annual Consumer " +
          "Prices Index (CPI) indexation option.",
        source: "Local renewal history \u00b7 Review required",
        keywords: ["retainer", "cpi", "day rate", "september"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 4
      },
      {
        query: "List audit pack source citations",
        title: "Audit pack citations indexed (28 refs)",
        body:
          "28 source references pair all 14 invoice PDFs with their " +
          "14 date-stamped bank-feed receipt lines so accountants can " +
          "sample transactions in minutes without cloud exports.",
        source: "Local audit index \u00b7 Read-only share",
        keywords: ["audit", "citation", "citations", "accountant"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 2
      }
    ]
  },
  "canary-wharf-night": {
    deskBox: [261.8, 145.9, 1178.2, 664.1],
    headerPill: "Guardrails Active",
    recents: [
      ["Thames Maritime Alert", true],
      ["Lloyd's Binder Checks", false],
      ["Verified Vendor Master", false],
      ["Q4 Bank Exceptions", false],
      ["Partner Call-Back Log", false]
    ],
    query:
      "Check the \u00a3184,500 bank change request from " +
      "Thames Maritime Brokers",
    layout: "guardrails",
    resultTitle: "QUARANTINED \u00b7 RISK SCORE 94 / 100",
    rows: [
      [
        "FAIL",
        "bad",
        "Lookalike domain",
        "thames-maritime-uk.example vs verified .example"
      ],
      [
        "FAIL",
        "bad",
        "Reply-To mismatch",
        "clearing@offshore-remit-desk.example"
      ],
      [
        "FAIL",
        "bad",
        "Unregistered bank",
        "00-00-99 / 00008417 differs from 2022 master"
      ],
      [
        "FAIL",
        "bad",
        "Coercion cues",
        "Unreachable by phone \u00b7 settle before 15:00"
      ]
    ],
    rowDetails: [
      {
        query: "Inspect lookalike domain \u2014 thames-maritime-uk.example",
        title: "Sender domain fails counterparty alignment",
        body:
          "Inbound email arrived from thames-maritime-uk.example rather " +
          "than your stored domain (thamesmaritime.example). It has " +
          "zero prior correspondence locally and failed Sender Policy " +
          "Framework (SPF) alignment.",
        source: "Local mail-header check \u00b7 Risk contribution +32",
        keywords: ["domain", "lookalike", "spf", "sender"],
        nextPromptIdx: 0,
        nextRecentIdx: 2
      },
      {
        query: "Inspect Reply-To \u2014 clearing@offshore-remit-desk.example",
        title: "Reply-To header redirects outside supplier domain",
        body:
          "The display name reads 'Thames Maritime Accounts', while the " +
          "hidden Reply-To header routes replies to " +
          "clearing@offshore-remit-desk.example \u2014 never seen across " +
          "19 prior verified settlements.",
        source: "Local SMTP header check \u00b7 Risk contribution +24",
        keywords: ["reply-to", "reply", "header", "offshore", "smtp"],
        nextPromptIdx: 0,
        nextRecentIdx: 2
      },
      {
        query: "Inspect unregistered bank \u2014 00-00-99 / 00008417",
        title: "Sort code & account absent from 2022 vendor master",
        body:
          "Requested details (00-00-99 / 00008417) differ from Thames " +
          "Maritime Brokers Ltd's verified London clearing account " +
          "locked in Vendor_Master_2026.csv since March 2022. Payment " +
          "entry is held automatically.",
        source: "Vendor_Master_2026.csv \u00b7 Risk contribution +26",
        keywords: ["00-00-99", "00008417", "sort code", "unregistered", "bank"],
        nextPromptIdx: 1,
        nextRecentIdx: 2
      },
      {
        query: "Inspect coercion cues \u2014 settle before 15:00",
        title: "Urgency & call-avoidance language flagged",
        body:
          "Message insists the \u00a3184,500 transfer must clear before " +
          "15:00 today and claims the finance director is unreachable " +
          "by telephone. Policy requires verbal verification on stored " +
          "directory line 020 7946 0612.",
        source: "Local tone guardrail \u00b7 Risk contribution +12",
        keywords: ["coercion", "urgency", "15:00", "unreachable", "tone"],
        nextPromptIdx: 0,
        nextRecentIdx: 4
      }
    ],
    summaryLabel: "MANDATORY CALL-BACK",
    summaryText: "Verify via directory line 020 7946 0612",
    greeting: "Fraud guardrails active across every payment email.",
    greetingSub: "Vendor master, mail headers and tone verified locally.",
    placeholderDone: "Ask about any check above, privacy, or pricing...",
    statusIndex: "Vendor master & 214 Q4 payment emails",
    recentThreads: [
      {
        query: "Check recent Lloyd's binder approvals",
        title: "Lloyd's binder checks clear (18 items)",
        body:
          "All 18 Q4 binder bordereaux cleared domain alignment, " +
          "Reply-To matching, and registered sort-code verification " +
          "against your approved counterparty directory.",
        source: "Local compliance log \u00b7 Illustrative",
        keywords: ["lloyd", "binder", "bordereaux"],
        relatedPromptIdx: 1,
        relatedRecentIdx: 2
      },
      {
        query: "Review verified vendor master file",
        title: "Vendor master integrity verified",
        body:
          "142 active supplier profiles are locked on a read-only " +
          "local store. Any bank-detail amendment automatically " +
          "triggers a dual-sign-off hold before entering payments.",
        source: "Vendor_Master_2026.csv \u00b7 Read-only",
        keywords: ["vendor", "master", "142", "supplier"],
        relatedPromptIdx: 1,
        relatedRecentIdx: 4
      },
      {
        query: "Show dated Q4 bank exceptions",
        title: "Q4 exception log (EX-41 to EX-43)",
        body:
          "Across 214 Q4 invoices: EX-41 (14 Oct, VAT typo \u2014 " +
          "cleared in 6 hours), EX-42 (02 Nov, duplicate PO prefix " +
          "\u2014 cleared in 19 hours), and EX-43 (Thames Maritime " +
          "\u00a3184,500 \u2014 held pending call-back).",
        source: "Local exception trail \u00b7 Zero cloud upload",
        keywords: ["exception", "exceptions", "ex-41", "ex-42", "ex-43"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 4
      },
      {
        query: "Show partner call-back log",
        title: "FY 2025/26 partner call-back register",
        body:
          "Four legitimate supplier bank changes were verbally " +
          "confirmed and countersigned by partners during FY 2025/26. " +
          "One open entry remains: Thames Maritime (\u00a3184,500) on " +
          "directory line 020 7946 0612.",
        source: "Partner governance log \u00b7 Sign-off required",
        keywords: ["call-back", "callback", "register", "0612"],
        relatedPromptIdx: 0,
        relatedRecentIdx: 3
      }
    ]
  },
  "hampstead-garden": {
    deskBox: [260.3, 144.7, 1179.7, 665.3],
    headerPill: "2,480 Local Files Indexed",
    recents: [
      ["NW3 Lease Break Audit", true],
      ["Meridian Holdings Retainer", false],
      ["Fitzjohns Yard Counterpart", false],
      ["Belsize Mews Deeds", false],
      ["2027 Diary Deadlines", false]
    ],
    query:
      "Find every break clause and rent review across our NW3 leases",
    layout: "archive",
    resultTitle: "3 NW3 lease clauses cited verbatim from local vault:",
    rows: [
      [
        "Lease_2022.pdf \u00b7 p.19 Cl.14.2",
        "ref",
        "18 Fitzjohns Yard",
        "Break 30 Sep 2027 \u00b7 Notice 31 Mar 2027"
      ],
      [
        "Chambers_2023.pdf \u00b7 p.11 Cl.9.1",
        "ref",
        "44 Heath Street",
        "Rent review 29 Sep 2027 \u00b7 \u00a394,000 p.a."
      ],
      [
        "Mews_Deed.pdf \u00b7 p.7 Cl.4.4",
        "ref",
        "7 Belsize Mews",
        "Rolling 6-month break \u00b7 Next 30 Jun 2027"
      ]
    ],
    rowDetails: [
      {
        query: "Inspect 18 Fitzjohns Yard \u2014 Lease_2022.pdf p.19 Cl.14.2",
        title: "18 Fitzjohns Yard \u2014 strict break clause excerpt",
        body:
          "Tenant break date falls on 30 September 2027, requiring " +
          "six months' prior written notice on or before 31 March " +
          "2027 by hand or recorded delivery, conditional on vacant " +
          "possession and nil principal rent arrears.",
        source: "Cited: Lease_2022.pdf \u00b7 p.19 Cl.14.2 & p.20 Cl.14.3",
        keywords: ["fitzjohns", "18", "lease_2022", "14.2"],
        nextPromptIdx: 0,
        nextRecentIdx: 2
      },
      {
        query: "Inspect 44 Heath Street \u2014 Chambers_2023.pdf p.11 Cl.9.1",
        title: "44 Heath Street \u2014 upward-only rent review",
        body:
          "Five-year open-market rent review takes effect on 29 " +
          "September 2027 against the current passing rent of " +
          "\u00a394,000 per annum. Either party may serve a trigger " +
          "notice from 29 March 2027 onwards.",
        source: "Cited: Chambers_2023.pdf \u00b7 p.11 Cl.9.1",
        keywords: ["heath", "44", "94,000", "94000", "rent review"],
        nextPromptIdx: 2,
        nextRecentIdx: 4
      },
      {
        query: "Inspect 7 Belsize Mews \u2014 Mews_Deed.pdf p.7 Cl.4.4",
        title: "7 Belsize Mews \u2014 rolling six-month break option",
        body:
          "Mutual rolling break permits termination on any quarter " +
          "day upon six months' written notice. The next notice " +
          "deadline is 30 June 2027 (for a 31 December 2027 exit). " +
          "Service charge caps remain linked to the Retail Prices " +
          "Index (RPI).",
        source: "Cited: Mews_Deed.pdf \u00b7 p.7 Cl.4.4",
        keywords: ["belsize", "mews", "mews_deed", "rolling", "rpi"],
        nextPromptIdx: 2,
        nextRecentIdx: 3
      }
    ],
    summaryLabel: "EARLIEST STRICT NOTICE",
    summaryText: "31 March 2027 (6 months' written notice)",
    greeting: "Ask anything across years of private documents.",
    greetingSub: "Leases, deeds and opinions cited to page & clause.",
    placeholderDone: "Ask about any NW3 lease, Outlook, or pricing...",
    statusIndex: "2,480 indexed PDFs (leases & deeds)",
    recentThreads: [
      {
        query: "Summarise Meridian Holdings retainer",
        title: "Meridian Holdings retainer highlights",
        body:
          "Current property advisory retainer covers three NW3 " +
          "commercial holdings through December 2027 with 30-day " +
          "notice for supplemental surveyor instructions.",
        source: "Cited: Retainer_2024.pdf \u00b7 p.4 Cl.3.1",
        keywords: ["meridian", "retainer", "holdings"],
        relatedPromptIdx: 0,
        relatedRecentIdx: 4
      },
      {
        query: "Check Fitzjohns Yard counterpart",
        title: "18 Fitzjohns Yard counterpart & title pack",
        body:
          "Executed counterpart lease and licence for alterations " +
          "are filed alongside the HM Land Registry title summary. " +
          "Notice for the 30 September 2027 break must be served " +
          "strictly by 31 March 2027.",
        source: "Cited: Lease_2022.pdf \u00b7 HM Land Registry summary",
        keywords: ["counterpart", "land registry", "alterations"],
        relatedPromptIdx: 1,
        relatedRecentIdx: 4
      },
      {
        query: "Locate Belsize Mews deed covenants",
        title: "7 Belsize Mews deed summary",
        body:
          "Rolling six-month break option allows notice before " +
          "30 June 2027 (for a 31 December 2027 exit). Service " +
          "charge caps remain linked to the Retail Prices Index " +
          "(RPI) with annual reconciliation in October.",
        source: "Cited: Mews_Deed.pdf \u00b7 p.7 Cl.4.4",
        keywords: ["covenants", "october", "service charge"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 4
      },
      {
        query: "Show complete 2027 diary chronology",
        title: "Four 2027 milestones across all 3 holdings",
        body:
          "15 January 2027 (surveyor walkthrough), 31 March 2027 " +
          "(18 Fitzjohns Yard strict break notice), 30 June 2027 " +
          "(7 Belsize Mews rolling notice window), and 29 September " +
          "2027 (44 Heath Street \u00a394,000 p.a. rent review).",
        source: "Extracted from 3 cited PDFs \u00b7 Draft .ics ready",
        keywords: ["2027", "diary", "deadlines", "chronology"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 1
      }
    ]
  },
  "mayfair-evening": {
    deskBox: [252.3, 139.6, 1187.7, 670.4],
    headerPill: "42 Routine Emails Filed",
    recents: [
      ["08:00 Morning Briefing", true],
      ["Family Trust Liquidity", false],
      ["Belsize Gallery Endorsement", false],
      ["14 Willow Mews Chain", false],
      ["42 Routine Emails Filed", false]
    ],
    query:
      "Prepare my 8am briefing across family trusts and overdue items",
    layout: "briefing",
    resultTitle:
      "Morning briefing (3 priority items \u00b7 42 routine filed):",
    rows: [
      [
        "P0",
        "bad",
        "Nordic Infra Fund IV \u2014 Capital Call",
        "\u20ac640,000 due Thu 14:00 \u00b7 Custodian check"
      ],
      [
        "P1",
        "warn",
        "Belsize Gallery \u2014 Transit Endorsement",
        "\u00a3250k NSI Gold courier \u00b7 Alarm cert 15 Jan"
      ],
      [
        "P1",
        "warn",
        "14 Willow Mews \u2014 Exchange Moved",
        "Brought forward to Thu 16:00 \u00b7 3 items due"
      ]
    ],
    rowDetails: [
      {
        query: "Inspect P0 \u2014 Nordic Infra Fund IV (\u20ac640,000)",
        title: "P0 \u00b7 Capital call notice verified against commitment",
        body:
          "Tranche 4 drawdown of \u20ac640,000 falls due Thursday at " +
          "14:00 (8.0% of total \u20ac8.0m commitment). Wire details " +
          "match the original subscription agreement; draft custodian " +
          "instruction awaits principal sign-off.",
        source: "Cited: NIF_IV_CallNotice_04.pdf \u00b7 Custodian clear",
        keywords: ["nordic", "infra", "640,000", "640000", "capital call"],
        nextPromptIdx: 0,
        nextRecentIdx: 1
      },
      {
        query: "Inspect P1 \u2014 Belsize Gallery endorsement (\u00a3250k)",
        title: "P1 \u00b7 Fine-art transit cover & alarm certificate",
        body:
          "Temporary \u00a3250,000 transit endorsement satisfies " +
          "National Security Inspectorate (NSI) Gold courier and " +
          "two-person attendance conditions. Note that the residence " +
          "alarm certificate requires renewal by 15 January 2027.",
        source: "Cited: Policy_Endorsement_09.pdf \u00b7 Draft ready",
        keywords: ["gallery", "transit", "endorsement", "nsi", "alarm"],
        nextPromptIdx: 2,
        nextRecentIdx: 2
      },
      {
        query: "Inspect P1 \u2014 14 Willow Mews exchange (Thu 16:00)",
        title: "P1 \u00b7 Exchange timetable & 3 missing items (WM-14)",
        body:
          "Counterparty solicitors brought exchange forward to " +
          "Thursday at 16:00. Five items are verified; only fresh " +
          "proof of funds (<90 days), the Electrical Installation " +
          "Condition Report (EICR) PDF, and lender valuation remain.",
        source: "Chain tracker (WM-14) \u00b7 Draft chaser staged",
        keywords: ["willow", "wm-14", "eicr", "exchange", "valuation"],
        nextPromptIdx: 1,
        nextRecentIdx: 3
      }
    ],
    summaryLabel: "HUMAN SIGN-OFF GATE",
    summaryText:
      "3 Items Awaiting Sign-Off \u00b7 Nothing Sent Automatically",
    greeting: "Good evening. Your calm morning briefing is ready.",
    greetingSub: "Urgent trust calls and deadlines surfaced before 08:00.",
    placeholderDone: "Ask about any briefing item, privacy, or pricing...",
    statusIndex: "42 routine emails filed \u00b7 3 priority items surfaced",
    recentThreads: [
      {
        query: "Review family trust liquidity",
        title: "Custodian balances ahead of Thursday's call",
        body:
          "Illustrative balances across both custodians: \u20ac1.18m in " +
          "EUR call deposits and \u00a3940,000 in Sterling instant-" +
          "access reserves \u2014 covering the \u20ac640,000 drawdown " +
          "with \u20ac540,000 Euro headroom remaining.",
        source: "Local treasury sheet \u00b7 Illustrative",
        keywords: ["liquidity", "custodian", "balances", "headroom"],
        relatedPromptIdx: 0,
        relatedRecentIdx: 4
      },
      {
        query: "Check Belsize Gallery endorsement",
        title: "Transit endorsement awaiting signature",
        body:
          "\u00a3250,000 fine-art courier endorsement verified for " +
          "National Security Inspectorate (NSI) Gold vehicle terms. " +
          "Alarm certificate expiry is flagged for 15 January 2027.",
        source: "Cited: Policy_Endorsement_09.pdf \u00b7 Draft ready",
        keywords: ["courier", "certificate", "signature"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 4
      },
      {
        query: "Open 14 Willow Mews chain progression",
        title: "Three-party chain progression (WM-14)",
        body:
          "Upper-chain search enquiries have cleared and deposit funds " +
          "are confirmed on account; five buyer compliance items are " +
          "verified. Three documents remain ahead of Thursday 16:00.",
        source: "Chain tracker (WM-14) \u00b7 Draft chaser staged",
        keywords: ["chain", "deposit", "searches", "progression"],
        relatedPromptIdx: 1,
        relatedRecentIdx: 4
      },
      {
        query: "Inspect the 42 filed routine emails",
        title: "Breakdown of 42 filed overnight emails",
        body:
          "19 custodian trade confirmations, 11 bank and card " +
          "statements, 8 research bulletins, and 4 routine supplier " +
          "receipts were filed into local folders \u2014 nothing " +
          "deleted, leaving only three decisions at 08:00.",
        source: "Local inbox rules \u00b7 Nothing deleted",
        keywords: ["42", "filed", "routine", "overnight"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 1
      }
    ]
  },
  "harley-street-clinic": {
    deskBox: [258.0, 142.3, 1182.0, 667.7],
    headerPill: "On-Site \u00b7 Clinic Vault",
    recents: [
      ["Part 35 Bundle Chronology", true],
      ["Insurer Fee Reconciliation", false],
      ["GP Dictation Letters", false],
      ["Theatre List & Pre-Auth", false],
      ["Clinic Secretary Queue", false]
    ],
    query:
      "Summarise the Part 35 bundle and flag unpaid insurer invoices",
    layout: "briefing",
    resultTitle:
      "Private clinic summary (2,140-page bundle & Q4 fees):",
    rows: [
      [
        "BUNDLE",
        "ref",
        "Part 35 Chronology \u2014 Mr Arthur Bramwell",
        "18 clinic dates extracted \u00b7 2 missing MRI reports"
      ],
      [
        "FEE GAP",
        "bad",
        "Insurer Remittance Underpayment",
        "\u00a31,480 shortfall across 3 theatre codes (OPCS mismatch)"
      ],
      [
        "LETTER",
        "warn",
        "GP Referral Reply \u2014 Dr Fiona MacLeod",
        "Draft staged for consultant sign-off \u00b7 6-week review"
      ]
    ],
    rowDetails: [
      {
        query: "Inspect Part 35 Chronology \u2014 Mr Arthur Bramwell",
        title: "Part 35 bundle chronology & 2 missing MRI reports",
        body:
          "Across the 2,140-page fictional bundle for Mr Arthur " +
          "Bramwell, 18 consultation and imaging dates were extracted " +
          "chronologically. Two Magnetic Resonance Imaging (MRI) " +
          "reports (March 2024 and November 2024) are absent.",
        source: "2,140 pages indexed locally \u00b7 Zero cloud upload",
        keywords: ["bramwell", "part 35", "chronology", "mri", "bundle"],
        nextPromptIdx: 1,
        nextRecentIdx: 4
      },
      {
        query: "Inspect Insurer Remittance Underpayment \u2014 \u00a31,480",
        title: "\u00a31,480 Q4 shortfall across 3 OPCS theatre codes",
        body:
          "Three Q4 remittances settled at lower Office of Population " +
          "Censuses and Surveys (OPCS) fee bands than agreed on your " +
          "consultant schedule: shortfalls of \u00a3620, \u00a3490, " +
          "and \u00a3370 (\u00a31,480 total). Query draft is staged.",
        source: "Q4_Remittance_Ledger.csv \u00b7 Consultant review",
        keywords: ["shortfall", "1,480", "1480", "opcs", "remittance"],
        nextPromptIdx: 0,
        nextRecentIdx: 1
      },
      {
        query: "Inspect GP Referral Reply \u2014 Dr Fiona MacLeod",
        title: "Draft clinic reply ready for consultant sign-off",
        body:
          "Formatted on clinic letterhead for Dr Fiona MacLeod, " +
          "summarising consultation attendance, the six-week review " +
          "window, and standard rehabilitation guidance. Draft only; " +
          "consultant approval is required before dispatch.",
        source: "Caldicott & UK GDPR aligned \u00b7 Zero cloud",
        keywords: ["macleod", "fiona", "gp", "referral", "letter"],
        nextPromptIdx: 2,
        nextRecentIdx: 2
      }
    ],
    summaryLabel: "CALDICOTT & UK GDPR",
    summaryText:
      "Zero Patient Data Leaves the Room \u00b7 Sign-Off Required",
    greeting: "Good morning. Private clinic administration ready.",
    greetingSub:
      "Letters, bundles and insurer checks run strictly on-site.",
    placeholderDone: "Ask about Mr Bramwell, Q4 fees, or UK GDPR...",
    statusIndex: "2,140-page bundle & Q4 remittance ledger",
    recentThreads: [
      {
        query: "Open Q4 insurer reconciliation batch",
        title: "42 Q4 remittances checked (39 matched in full)",
        body:
          "Of 42 private-insurer remittances reconciled locally in " +
          "Q4, 39 matched your published consultant fee schedule in " +
          "full; three theatre settlements underpaid by \u00a31,480 " +
          "combined due to lower OPCS bandings.",
        source: "Local remittance CSV \u00b7 Illustrative",
        keywords: ["batch", "42", "39", "reconciled"],
        relatedPromptIdx: 0,
        relatedRecentIdx: 4
      },
      {
        query: "Review pending GP dictation letters",
        title: "2 GP referral replies awaiting sign-off",
        body:
          "Two post-clinic General Practitioner (GP) letters \u2014 " +
          "including Dr Fiona MacLeod's six-week review reply \u2014 " +
          "are formatted on clinic letterhead from local dictation " +
          "and staged for consultant sign-off.",
        source: "Caldicott-aligned draft folder \u00b7 Zero cloud",
        keywords: ["dictation", "replies", "letterhead"],
        relatedPromptIdx: 2,
        relatedRecentIdx: 4
      },
      {
        query: "Check theatre list & pre-auth",
        title: "Next week's theatre list complete",
        body:
          "All four booked procedures carry confirmed insurer " +
          "pre-authorisation codes and signed consent copies in " +
          "the local encrypted clinic folder.",
        source: "On-site clinic diary \u00b7 Illustrative",
        keywords: ["theatre", "pre-auth", "consent", "booked"],
        relatedPromptIdx: 0,
        relatedRecentIdx: 4
      },
      {
        query: "Show clinic secretary queue",
        title: "3 administrative actions queued locally",
        body:
          "One insurer shortfall note, one missing-MRI solicitor " +
          "chaser, and one GP reply are staged for morning review " +
          "with zero external cloud processing.",
        source: "Clinic vault queue \u00b7 Human sign-off gate",
        keywords: ["secretary", "queue", "morning"],
        relatedPromptIdx: 1,
        relatedRecentIdx: 1
      }
    ]
  }
});

/**
 * Step 9b: Interactive follow-up prompt bridge synchronised to whichever of
 * the 5 London Cinema Opener scenarios loaded on this visit.
 */
const BRIDGE_SCENES = Object.freeze({
  "city-office": {
    heading: "Caledonian North Sea Exploration Ltd \u00b7 \u00a32,478,660",
    demoHref: "demo/#accounts",
    demoLabel: "Inspect full FX ledger demo \u2192",
    prompts: [
      {
        label: "How can we reduce currency exposure?",
        title: "Currency exposure breakdown (FY 2025/26)",
        body:
          "83.4% of revenue (\u00a32,066,160) was billed outside Sterling " +
          "\u2014 led by USD (45.1%), EUR (23.5%), and NOK (14.7%). Moving " +
          "renewal invoices to quarterly GBP collars or matching EUR " +
          "supplier outgoings cuts unhedged FX swings by roughly \u00a31.4m.",
        source: "Derived from 14 local invoices \u00b7 Illustrative example"
      },
      {
        label: "Compare margin by currency vs last year",
        title: "Margin by currency vs prior year",
        body:
          "Gross margin held strongest on GBP (\u00a3412,500, 61.2%) and " +
          "EUR (58.4%). USD margin eased 2.8 points year-on-year after " +
          "Sterling strengthened across Q3, while NOK receivables carried " +
          "the slowest average settlement window at 49 days.",
        source: "Compared against FY 2024/25 local ledger \u00b7 Illustrative"
      },
      {
        label: "Draft a board summary for renewal",
        title: "Draft board summary ready for review",
        body:
          "FY 2025/26 billings for Caledonian North Sea Exploration Ltd " +
          "reached \u00a32,478,660 across four currencies. Recommended " +
          "renewal items: cap USD settlement delay at 30 days, add a 4% " +
          "FX band clause, and confirm direct GBP invoicing for UK work.",
        source: "One-page Word draft staged locally \u00b7 Approval required"
      }
    ]
  },
  "canary-wharf-night": {
    heading: "Thames Maritime Alert \u00b7 \u00a3184,500 Held",
    demoHref: "demo/#guardrails",
    demoLabel: "Inspect fraud guardrails demo \u2192",
    prompts: [
      {
        label: "Draft urgent alert for senior partner",
        title: "Partner escalation drafted locally",
        body:
          "Inbound bank-change request for \u00a3184,500 quarantined with " +
          "risk score 94 / 100. Lookalike sender domain, external Reply-To " +
          "and unregistered sort code 00-00-99 triggered an immediate hold. " +
          "Mandatory verbal check required via directory 020 7946 0612.",
        source: "Draft staged for partner review \u00b7 Nothing sent"
      },
      {
        label: "Show verified vendor master history",
        title: "Stored vendor master record (since 2022)",
        body:
          "Thames Maritime Brokers Ltd has cleared 19 Sterling settlements " +
          "against its pre-verified London clearing account since March " +
          "2022 with zero prior bank-detail amendments. No formal notice " +
          "of account migration appears in your local archive.",
        source: "Matched against local vendor master \u00b7 Illustrative"
      },
      {
        label: "Inspect Q4 payment exceptions",
        title: "Q4 exception summary (3 flagged)",
        body:
          "Across 214 supplier invoices checked on-site in Q4, two routine " +
          "VAT discrepancies were cleared inside 24 hours and this single " +
          "lookalike bank-change email was quarantined before reaching " +
          "the payments queue.",
        source: "Local audit trail logged \u00b7 Zero cloud upload"
      }
    ]
  },
  "hampstead-garden": {
    heading: "NW3 Lease Break Audit \u00b7 3 Cited PDFs",
    demoHref: "demo/#archive",
    demoLabel: "Inspect cited archive demo \u2192",
    prompts: [
      {
        label: "Draft break notice reminder for Meridian Holdings",
        title: "Written notice reminder prepared",
        body:
          "18 Fitzjohns Yard carries a strict tenant break option on 30 " +
          "September 2027 requiring six months' prior written notice on or " +
          "before 31 March 2027, conditional upon vacant possession and nil " +
          "principal rent arrears.",
        source: "Cited: Lease_2022.pdf \u00b7 p.19 Cl.14.2"
      },
      {
        label: "Check dilapidations & vacant possession terms",
        title: "Conditional break obligations checked",
        body:
          "The break clause requires delivery by hand or recorded post to " +
          "the Landlord's registered office, with no material breach of " +
          "repairing covenants. Schedule an external surveyor walkthrough " +
          "at least 90 days before notice service.",
        source: "Cited: Lease_2022.pdf \u00b7 p.20 Cl.14.3"
      },
      {
        label: "Export 2027 lease deadlines to Outlook",
        title: "4 diary reminders staged locally",
        body:
          "Calendar alerts prepared for 15 January 2027 (surveyor " +
          "check), 31 March 2027 (18 Fitzjohns Yard break notice), " +
          "30 June 2027 (7 Belsize Mews rolling notice window), and " +
          "29 September 2027 (44 Heath Street \u00a394,000 p.a. rent " +
          "review). Nothing is written to Outlook until approved.",
        source: "Draft .ics staged on-site \u00b7 Human approval required"
      }
    ]
  },
  "mayfair-evening": {
    heading: "08:00 Morning Briefing \u00b7 3 Priority Items",
    demoHref: "demo/#threads",
    demoLabel: "Inspect thread briefing demo \u2192",
    prompts: [
      {
        label: "Draft the \u20ac640,000 custodian instruction",
        title: "Custodian instruction staged for review",
        body:
          "Nordic Infra Fund IV capital call notice (\u20ac640,000) falls " +
          "due Thursday 14:00. Draft payment instruction matches your " +
          "standing EUR custody account and attaches the signed call " +
          "schedule for principal sign-off.",
        source: "Draft prepared locally \u00b7 Approval required"
      },
      {
        label: "Chase the 3 missing Willow Mews items",
        title: "Polite chaser note ready (WM-14)",
        body:
          "Exchange moved forward to Thursday 16:00. Draft replies only " +
          "request the 3 missing items: fresh proof of funds (<90 days), " +
          "the omitted Electrical Installation Condition Report (EICR) " +
          "PDF attachment, and the formal lender valuation letter.",
        source: "5 verified items excluded from chaser \u00b7 Draft only"
      },
      {
        label: "Summarise this week's trust liquidity",
        title: "Weekly trust cash position ready",
        body:
          "Combined Sterling and Euro call balances cover Thursday's " +
          "\u20ac640,000 commitment with headroom remaining across both " +
          "custodian accounts. 42 routine overnight confirmations were " +
          "filed silently without interrupting your morning.",
        source: "42 routine emails filed locally \u00b7 Illustrative"
      }
    ]
  },
  "harley-street-clinic": {
    heading: "Harley Street Clinic \u00b7 Part 35 & Fee Check",
    demoHref: "demo/#voice",
    demoLabel: "Inspect clinic letter & voice demo \u2192",
    prompts: [
      {
        label: "Draft the insurer fee shortfall query",
        title: "Remittance shortfall draft ready",
        body:
          "Three Q4 theatre remittances applied lower OPCS fee bands than " +
          "agreed on your published consultant schedule, leaving a " +
          "\u00a31,480 shortfall. A courteous reconciliation letter cites " +
          "each anonymised invoice reference and awaits sign-off.",
        source: "Draft staged locally \u00b7 Nothing sent automatically"
      },
      {
        label: "List the 2 missing MRI dates for solicitors",
        title: "Part 35 missing-records schedule",
        body:
          "Across the 2,140-page fictional bundle for Mr Arthur Bramwell, " +
          "18 clinic dates were ordered chronologically and two referenced " +
          "MRI reports are absent from the supplied PDF pack. A concise " +
          "request note is ready for instructing solicitors.",
        source: "2,140 pages indexed on-site \u00b7 Zero cloud upload"
      },
      {
        label: "Prepare Dr MacLeod's clinic letter for sign-off",
        title: "GP referral reply awaiting consultant approval",
        body:
          "Post-clinic correspondence to Dr Fiona MacLeod summarises the " +
          "appointment date, planned follow-up window in six weeks, and " +
          "standard physiotherapy sheet issued. Administrative draft only; " +
          "consultant sign-off is required before release.",
        source: "Caldicott & UK GDPR aligned \u00b7 Approval required"
      }
    ]
  }
});

let bridgeRefs = null;
let activeBridgePrompts = [];

/**
 * Display one follow-up answer card and mark its chip as active.
 * @param {number} index Zero-based index into activeBridgePrompts.
 */
function showBridgePrompt(index) {
  if (!bridgeRefs || !activeBridgePrompts.length) return;
  const prompt = activeBridgePrompts[index] || activeBridgePrompts[0];
  bridgeRefs.chips.forEach((chip, i) => {
    const active = i === index;
    chip.classList.toggle("is-active", active);
    chip.setAttribute("aria-pressed", active ? "true" : "false");
  });
  bridgeRefs.titleEl.textContent = prompt.title;
  bridgeRefs.bodyEl.textContent = prompt.body;
  bridgeRefs.sourceEl.textContent = prompt.source;
}

/**
 * Synchronise the follow-up bridge copy, chips, and demo link to a scene.
 * @param {string} sceneId One of the keys in BRIDGE_SCENES.
 */
function updateFollowupBridge(sceneId) {
  if (!bridgeRefs) return;
  const cfg = BRIDGE_SCENES[sceneId] || BRIDGE_SCENES["city-office"];
  activeBridgePrompts = cfg.prompts;

  if (bridgeRefs.headingEl) {
    bridgeRefs.headingEl.textContent = cfg.heading;
  }
  if (bridgeRefs.demoLinkEl) {
    bridgeRefs.demoLinkEl.setAttribute("href", cfg.demoHref);
    bridgeRefs.demoLinkEl.textContent = cfg.demoLabel;
  }
  if (bridgeRefs.sceneSelect) {
    bridgeRefs.sceneSelect.value = sceneId in BRIDGE_SCENES
      ? sceneId
      : "city-office";
  }
  bridgeRefs.chips.forEach((chip, idx) => {
    if (cfg.prompts[idx]) {
      chip.textContent = cfg.prompts[idx].label;
    }
  });
  showBridgePrompt(0);
}

/**
 * Bind follow-up chip listeners once and populate the initial scene copy.
 */
function initFollowupBridge() {
  const chips = document.querySelectorAll("[data-followup]");
  const headingEl = document.getElementById("followup-bridge-heading");
  const titleEl = document.getElementById("followup-bridge-title");
  const bodyEl = document.getElementById("followup-bridge-body");
  const sourceEl = document.getElementById("followup-bridge-source");
  const demoLinkEl = document.getElementById("followup-bridge-demo-link");
  const sceneSelect = document.getElementById("bridge-scene-select");

  if (!chips.length || !titleEl || !bodyEl || !sourceEl) {
    return;
  }

  bridgeRefs = {
    chips,
    headingEl,
    titleEl,
    bodyEl,
    sourceEl,
    demoLinkEl,
    sceneSelect
  };
  chips.forEach((chip, idx) => {
    chip.addEventListener("click", () => showBridgePrompt(idx));
  });

  if (sceneSelect) {
    sceneSelect.addEventListener("change", () => {
      const nextId = sceneSelect.value;
      if (typeof onExternalSceneSelect === "function") {
        onExternalSceneSelect(nextId);
      } else {
        updateFollowupBridge(nextId);
      }
    });
  }

  const sceneId =
    (window.__HC_HERO_SCENE && window.__HC_HERO_SCENE.id) || "city-office";
  updateFollowupBridge(sceneId);
}

/**
 * Step 10: Bootstrap the application once the DOM is ready.
 */
function bootstrapApp() {
  // 1. Inject centralised brand tokens across the page.
  applyBrandConfig();

  // 2. Bind the ten-practice "A typical morning" tabs and mobile dropdown.
  document.querySelectorAll("[data-vertical-tab]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const vId = btn.getAttribute("data-vertical-tab");
      selectVerticalDemo(vId);
    });
  });
  const mobileSelect = document.getElementById("daily-screen-select");
  if (mobileSelect) {
    mobileSelect.addEventListener("change", () => {
      selectVerticalDemo(mobileSelect.value);
    });
  }

  // 3. Show the default practice type.
  selectVerticalDemo("legal");

  // 4. Initialise enquiry form, cinema opener, and bridge.
  initConsultationBuilder();
  initCinemaOpener();
  initFollowupBridge();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", bootstrapApp);
} else {
  bootstrapApp();
}
