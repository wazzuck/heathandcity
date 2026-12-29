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
  const lsMobileHome = document.getElementById("live-screen-mobile-home");
  const lsStatusBtn = document.getElementById("live-screen-status-btn");
  const lsPrivacyBtn = document.getElementById("live-screen-privacy-btn");
  const lsStatusPopover = document.getElementById(
    "live-screen-status-popover"
  );
  const lsStatusClose = document.getElementById("live-screen-status-close");
  const lsStatusIndex = document.getElementById("live-screen-status-index");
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
  const lsChips = liveScreen
    ? liveScreen.querySelectorAll("[data-live-followup]")
    : [];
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

  function bindClickableRow(el, idx) {
    el.classList.add("is-clickable");
    el.setAttribute("role", "button");
    el.setAttribute("tabindex", "0");
    const targetIdx = Math.min(idx, 2);
    el.addEventListener("click", () => handleLiveFollowupClick(targetIdx));
    el.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        handleLiveFollowupClick(targetIdx);
      }
    });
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
      ["GBP EQUIVALENT", "is-num"]
    ].forEach(([label, cls]) => {
      headRow.appendChild(makeEl("th", cls, label));
    });
    thead.appendChild(headRow);
    table.appendChild(thead);

    const tbody = makeEl("tbody");
    mon.tableRows.forEach(([cur, native, fx, gbp], idx) => {
      const tr = makeEl("tr");
      tr.appendChild(makeEl("td", "is-cur", cur));
      tr.appendChild(makeEl("td", "is-num", native));
      tr.appendChild(makeEl("td", "is-num", fx));
      tr.appendChild(makeEl("td", "is-num is-gbp", gbp));
      bindClickableRow(tr, idx);
      tbody.appendChild(tr);
    });
    table.appendChild(tbody);

    const tfoot = makeEl("tfoot");
    const totRow = makeEl("tr");
    const lblTd = makeEl("td", "", mon.totalLabel);
    lblTd.setAttribute("colspan", "3");
    totRow.appendChild(lblTd);
    totRow.appendChild(makeEl("td", "is-num is-total-val", mon.totalValue));
    tfoot.appendChild(totRow);
    table.appendChild(tfoot);
    frag.appendChild(table);

    const cards = makeEl("div", "live-fx-cards");
    mon.tableRows.forEach(([cur, native, fx, gbp], idx) => {
      const card = makeEl("div", "live-fx-card");
      const left = makeEl("div", "live-fx-card__left");
      left.appendChild(makeEl("span", "live-fx-card__cur", cur));
      left.appendChild(
        makeEl("span", "live-fx-card__meta", `${native} \u00b7 FX ${fx}`)
      );
      card.appendChild(left);
      card.appendChild(makeEl("span", "live-fx-card__gbp", gbp));
      bindClickableRow(card, idx);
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
        const row = makeEl("div", "live-row live-row--archive");
        const top = makeEl("div", "live-row__archive-top");
        top.appendChild(makeEl("span", "live-row__title", title));
        top.appendChild(makeEl("span", badgeCls, badge));
        row.appendChild(top);
        row.appendChild(makeEl("span", "live-row__detail", detail));
        bindClickableRow(row, idx);
        list.appendChild(row);
      } else {
        const row = makeEl("div", "live-row");
        row.appendChild(makeEl("span", badgeCls, badge));
        const contentCls = mon.layout === "guardrails"
          ? "live-row__content live-row__content--inline"
          : "live-row__content";
        const content = makeEl("div", contentCls);
        const titleTxt = mon.layout === "guardrails" ? `${title}:` : title;
        content.appendChild(makeEl("span", "live-row__title", titleTxt));
        content.appendChild(makeEl("span", "live-row__detail", detail));
        row.appendChild(content);
        bindClickableRow(row, idx);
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

  function setStatusPopoverOpen(isOpen) {
    if (!lsStatusPopover) return;
    lsStatusPopover.hidden = !isOpen;
    const val = isOpen ? "true" : "false";
    if (lsStatusBtn) lsStatusBtn.setAttribute("aria-expanded", val);
    if (lsPrivacyBtn) lsPrivacyBtn.setAttribute("aria-expanded", val);
  }

  function setActiveRecent(idx) {
    if (!lsRecents) return;
    lsRecents.querySelectorAll("[data-recent-idx]").forEach((btn) => {
      const btnIdx = parseInt(btn.getAttribute("data-recent-idx"), 10);
      const active = btnIdx === idx;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-current", active ? "true" : "false");
    });
  }

  function renderThreadResponse(queryText, title, body, source, delayMs) {
    clearThinkingTimer();
    setStatusPopoverOpen(false);
    if (lsSummaryView) lsSummaryView.hidden = true;
    if (lsNewView) lsNewView.hidden = true;
    if (lsThreadView) lsThreadView.hidden = false;
    if (lsNewBtn) lsNewBtn.classList.remove("is-active");
    if (lsActiveQ) lsActiveQ.textContent = queryText;
    if (lsThinking) lsThinking.hidden = false;
    if (lsAnswerCard) lsAnswerCard.hidden = true;
    if (lsBody) lsBody.scrollTop = 0;

    thinkingTimer = window.setTimeout(() => {
      thinkingTimer = null;
      if (lsThinking) lsThinking.hidden = true;
      if (lsAnswerTitle) lsAnswerTitle.textContent = title;
      if (lsAnswerBody) lsAnswerBody.textContent = body;
      if (lsAnswerSource) lsAnswerSource.textContent = source;
      if (lsAnswerCard) lsAnswerCard.hidden = false;
    }, delayMs);
  }

  function handleRecentClick(idx) {
    if (idx === 0) {
      resetLiveScreenView();
      return;
    }
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    const thread = mon.recentThreads && mon.recentThreads[idx - 1];
    if (!thread) return;
    setActiveRecent(idx);
    lsChips.forEach((chip) => {
      chip.classList.remove("is-active");
      chip.setAttribute("aria-pressed", "false");
    });
    renderThreadResponse(
      thread.query,
      thread.title,
      thread.body,
      thread.source,
      280
    );
  }

  function openNewChatView() {
    clearThinkingTimer();
    setStatusPopoverOpen(false);
    setActiveRecent(-1);
    if (lsNewBtn) lsNewBtn.classList.add("is-active");
    if (lsSummaryView) lsSummaryView.hidden = true;
    if (lsThreadView) lsThreadView.hidden = true;
    if (lsNewView) lsNewView.hidden = false;
    if (lsBody) lsBody.scrollTop = 0;
    if (lsInput) lsInput.focus();
  }

  function scoreQueryTokens(tokens, text) {
    const hay = text.toLowerCase();
    let score = 0;
    tokens.forEach((tok) => {
      if (hay.includes(tok)) score += 1;
    });
    return score;
  }

  function handleComposerSubmit(rawText) {
    const trimmed = rawText.trim();
    if (!trimmed) {
      handleLiveFollowupClick(0);
      return;
    }
    const cfg =
      BRIDGE_SCENES[currentScene.id] || BRIDGE_SCENES["city-office"];
    const mon = MONITOR_SCENES[currentScene.id] ||
      MONITOR_SCENES["city-office"];
    const tokens = trimmed
      .toLowerCase()
      .replace(/[^a-z0-9\s]/g, " ")
      .split(/\s+/)
      .filter((t) => t.length >= 3);

    let bestPromptIdx = -1;
    let bestThread = null;
    let bestScore = 0;

    cfg.prompts.forEach((p, idx) => {
      const sc = scoreQueryTokens(
        tokens,
        `${p.label} ${p.title} ${p.body}`
      );
      if (sc > bestScore) {
        bestScore = sc;
        bestPromptIdx = idx;
        bestThread = null;
      }
    });

    (mon.recentThreads || []).forEach((t) => {
      const sc = scoreQueryTokens(tokens, `${t.query} ${t.title} ${t.body}`);
      if (sc > bestScore) {
        bestScore = sc;
        bestThread = t;
        bestPromptIdx = -1;
      }
    });

    setActiveRecent(-1);
    lsChips.forEach((chip) => {
      const chipIdx = parseInt(chip.getAttribute("data-live-followup"), 10);
      const active = bestPromptIdx >= 0 && chipIdx === bestPromptIdx;
      chip.classList.toggle("is-active", active);
      chip.setAttribute("aria-pressed", active ? "true" : "false");
    });

    if (bestScore >= 1 && bestPromptIdx >= 0) {
      const p = cfg.prompts[bestPromptIdx];
      renderThreadResponse(trimmed, p.title, p.body, p.source, 350);
      showBridgePrompt(bestPromptIdx);
    } else if (bestScore >= 1 && bestThread) {
      renderThreadResponse(
        trimmed,
        bestThread.title,
        bestThread.body,
        bestThread.source,
        350
      );
    } else {
      renderThreadResponse(
        trimmed,
        "Local preview assistant ready",
        "This showcase screen previews indexed files for " +
          `${mon.statusIndex}. Try one of the follow-up prompts below ` +
          "or open the full interactive suite to test custom text.",
        "Zero cloud upload \u00b7 Illustrative on-site preview",
        350
      );
    }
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
        btn.addEventListener("click", () => handleRecentClick(idx));
        li.appendChild(btn);
        lsRecents.appendChild(li);
      });
    }
    if (lsPill) lsPill.textContent = mon.headerPill;
    if (lsStatusIndex) lsStatusIndex.textContent = mon.statusIndex;
    if (lsQuery) lsQuery.textContent = mon.query;
    if (lsGreeting) lsGreeting.textContent = mon.greeting;
    if (lsGreetingSub) lsGreetingSub.textContent = mon.greetingSub;
    if (lsInput) {
      lsInput.setAttribute(
        "placeholder",
        portraitMq.matches ? "Ask a follow-up..." : mon.placeholderDone
      );
    }

    if (lsStarterList) {
      lsStarterList.innerHTML = "";
      const starters = [
        [mon.query, () => resetLiveScreenView()]
      ];
      cfg.prompts.forEach((p, idx) => {
        starters.push([p.label, () => handleLiveFollowupClick(idx)]);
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

    lsChips.forEach((chip) => {
      const idx = parseInt(chip.getAttribute("data-live-followup"), 10);
      const labelEl = chip.querySelector(".live-screen__chip-label");
      if (labelEl && cfg.prompts[idx]) {
        labelEl.textContent = cfg.prompts[idx].label;
      }
      chip.classList.remove("is-active");
      chip.setAttribute("aria-pressed", "false");
    });

    if (lsDemoLink) {
      lsDemoLink.setAttribute("href", cfg.demoHref);
      lsDemoLink.textContent = portraitMq.matches
        ? "Full demo \u2192"
        : cfg.demoLabel;
    }
  }

  function resetLiveScreenView() {
    clearThinkingTimer();
    setStatusPopoverOpen(false);
    setActiveRecent(0);
    if (lsNewBtn) lsNewBtn.classList.remove("is-active");
    if (lsSummaryView) lsSummaryView.hidden = false;
    if (lsThreadView) lsThreadView.hidden = true;
    if (lsNewView) lsNewView.hidden = true;
    if (lsThinking) lsThinking.hidden = true;
    if (lsAnswerCard) lsAnswerCard.hidden = true;
    lsChips.forEach((chip) => {
      chip.classList.remove("is-active");
      chip.setAttribute("aria-pressed", "false");
    });
    if (lsBody) lsBody.scrollTop = 0;
  }

  function hideLiveScreen() {
    if (!liveScreen) return;
    clearThinkingTimer();
    setStatusPopoverOpen(false);
    if (lsInput) lsInput.value = "";
    if (lsSendBtn) lsSendBtn.classList.remove("has-text");
    liveScreen.classList.remove("is-visible", "is-awake");
    liveScreen.hidden = true;
    resetLiveScreenView();
  }

  function showLiveScreen() {
    if (!liveScreen || posterFallbackActive) return;
    positionLiveScreen();
    resetLiveScreenView();
    liveScreen.hidden = false;
    liveScreen.classList.remove("is-visible", "is-awake");
    void liveScreen.offsetWidth;
    window.requestAnimationFrame(() => {
      if (!video.ended || posterFallbackActive) return;
      liveScreen.classList.add("is-visible", "is-awake");
    });
  }

  function handleLiveFollowupClick(idx) {
    const cfg =
      BRIDGE_SCENES[currentScene.id] || BRIDGE_SCENES["city-office"];
    const prompt = cfg.prompts[idx] || cfg.prompts[0];
    if (!prompt || !lsThreadView) return;

    setActiveRecent(0);
    lsChips.forEach((chip) => {
      const chipIdx = parseInt(chip.getAttribute("data-live-followup"), 10);
      const active = chipIdx === idx;
      chip.classList.toggle("is-active", active);
      chip.setAttribute("aria-pressed", active ? "true" : "false");
    });

    renderThreadResponse(
      prompt.label,
      prompt.title,
      prompt.body,
      prompt.source,
      350
    );
    showBridgePrompt(idx);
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

  lsChips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const idx = parseInt(chip.getAttribute("data-live-followup"), 10);
      if (!isNaN(idx)) handleLiveFollowupClick(idx);
    });
  });

  if (lsBackBtn) {
    lsBackBtn.addEventListener("click", resetLiveScreenView);
  }
  if (lsNewBackBtn) {
    lsNewBackBtn.addEventListener("click", resetLiveScreenView);
  }
  if (lsMobileHome) {
    lsMobileHome.addEventListener("click", resetLiveScreenView);
  }
  if (lsNewBtn) {
    lsNewBtn.addEventListener("click", openNewChatView);
  }

  if (lsStatusBtn) {
    lsStatusBtn.addEventListener("click", (event) => {
      event.stopPropagation();
      setStatusPopoverOpen(Boolean(lsStatusPopover && lsStatusPopover.hidden));
    });
  }
  if (lsPrivacyBtn) {
    lsPrivacyBtn.addEventListener("click", (event) => {
      event.stopPropagation();
      setStatusPopoverOpen(Boolean(lsStatusPopover && lsStatusPopover.hidden));
    });
  }
  if (lsStatusClose) {
    lsStatusClose.addEventListener("click", () => setStatusPopoverOpen(false));
  }
  if (liveScreen) {
    liveScreen.addEventListener("click", (event) => {
      if (
        lsStatusPopover &&
        !lsStatusPopover.hidden &&
        !lsStatusPopover.contains(event.target)
      ) {
        setStatusPopoverOpen(false);
      }
    });
    liveScreen.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && lsStatusPopover && !lsStatusPopover.hidden) {
        setStatusPopoverOpen(false);
      }
    });
  }

  if (lsInput && lsSendBtn) {
    lsInput.addEventListener("input", () => {
      lsSendBtn.classList.toggle("has-text", lsInput.value.trim().length > 0);
    });
  }
  if (lsComposer) {
    lsComposer.addEventListener("submit", (event) => {
      event.preventDefault();
      const val = lsInput ? lsInput.value : "";
      if (lsInput) lsInput.value = "";
      if (lsSendBtn) lsSendBtn.classList.remove("has-text");
      handleComposerSubmit(val);
    });
  }

  window.addEventListener("resize", () => {
    if (liveScreen && !liveScreen.hidden) {
      positionLiveScreen();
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
      positionLiveScreen();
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
 * Per-scene monitor coordinates (1440x810 desktop space) and initial Warm
 * Paper UI summary state matching the final frame of each hero video.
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
    totalLabel: "Total Revenue (converted to GBP)",
    totalValue: "\u00a32,478,660",
    greeting: "Good morning. Ask anything across your office records.",
    greetingSub:
      "Invoices, shared emails, statements and archives indexed locally.",
    placeholderDone:
      "Ask a follow-up about currency exposure or invoices...",
    statusIndex: "14 invoices & FX ledger (FY 2025/26)",
    recentThreads: [
      {
        query: "Show Q4 currency exposure concentration",
        title: "Q4 foreign-currency concentration memo",
        body:
          "USD and EUR accounted for 68.6% of FY 2025/26 billings, " +
          "peaking in Q4 during North Sea charter renewals. A 4% " +
          "quarterly collar keeps budget variance within \u00a362,000.",
        source: "Derived from Q4 FX ledger \u00b7 Illustrative"
      },
      {
        query: "Reconcile the 2025/26 invoice ledger",
        title: "14 invoices reconciled to \u00a32,478,660",
        body:
          "All 14 issued invoices across USD, EUR, NOK, and GBP match " +
          "bank receipts with zero duplicate entries or missing VAT " +
          "references. Settlement averages 31 days overall.",
        source: "Local Excel & PDF invoice pack \u00b7 Zero cloud"
      },
      {
        query: "Summarise renewal fee adjustments",
        title: "Proposed renewal schedule ready",
        body:
          "Recommended terms: cap USD settlement windows at 30 days, " +
          "issue UK onshore lines in GBP, and add an annual CPI " +
          "review clause ahead of the September renewal.",
        source: "Draft renewal note staged locally \u00b7 Review required"
      },
      {
        query: "List audit pack source citations",
        title: "Audit pack citations indexed (28 refs)",
        body:
          "Every total links directly to its local invoice PDF and " +
          "date-stamped bank feed row so external accountants can " +
          "sample transactions in minutes without cloud exports.",
        source: "Local audit index \u00b7 Read-only share"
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
    summaryLabel: "MANDATORY CALL-BACK",
    summaryText: "Verify via directory line 020 7946 0612",
    greeting: "Fraud guardrails active across every payment email.",
    greetingSub: "Vendor master, mail headers and tone verified locally.",
    placeholderDone: "Ask a follow-up about Thames Maritime...",
    statusIndex: "Vendor master & 214 Q4 payment emails",
    recentThreads: [
      {
        query: "Check recent Lloyd's binder approvals",
        title: "Lloyd's binder checks clear (18 items)",
        body:
          "All 18 Q4 binder bordereaux cleared domain alignment, " +
          "Reply-To matching, and registered sort-code verification " +
          "against your approved counterparty directory.",
        source: "Local compliance log \u00b7 Illustrative"
      },
      {
        query: "Review verified vendor master file",
        title: "Vendor master integrity verified",
        body:
          "142 active supplier profiles are locked on a read-only " +
          "local store. Any bank-detail amendment automatically " +
          "triggers a dual-sign-off hold before entering payments.",
        source: "Vendor_Master_2026.csv \u00b7 Read-only"
      },
      {
        query: "List Q4 bank exceptions",
        title: "3 Q4 exceptions resolved or held",
        body:
          "Two minor VAT formatting mismatches were corrected by " +
          "accounts staff within 24 hours; the \u00a3184,500 Thames " +
          "Maritime request remains quarantined pending call-back.",
        source: "Local exception trail \u00b7 Zero cloud upload"
      },
      {
        query: "Show partner call-back log",
        title: "Mandatory call-back template staged",
        body:
          "No outbound payment release is recorded until a partner " +
          "completes independent verbal verification on the stored " +
          "directory number 020 7946 0612.",
        source: "Partner governance log \u00b7 Sign-off required"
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
        "Rolling 6-mo break \u00b7 Next 30 Jun 2027"
      ]
    ],
    summaryLabel: "EARLIEST STRICT NOTICE",
    summaryText: "31 March 2027 (6 months' written notice)",
    greeting: "Ask anything across years of private documents.",
    greetingSub: "Leases, deeds and opinions cited to page & clause.",
    placeholderDone: "Ask a follow-up about NW3 leases...",
    statusIndex: "2,480 indexed PDFs (leases & deeds)",
    recentThreads: [
      {
        query: "Summarise Meridian Holdings retainer",
        title: "Meridian Holdings retainer highlights",
        body:
          "Current property advisory retainer covers three NW3 " +
          "commercial holdings through December 2027 with 30-day " +
          "notice for supplemental surveyor instructions.",
        source: "Cited: Retainer_2024.pdf \u00b7 p.4 Cl.3.1"
      },
      {
        query: "Check Fitzjohns Yard counterpart",
        title: "18 Fitzjohns Yard counterpart status",
        body:
          "Executed counterpart and licence for alterations are " +
          "filed together. Notice to exercise the 30 September " +
          "2027 break must be served strictly by 31 March 2027.",
        source: "Cited: Lease_2022.pdf \u00b7 p.19 Cl.14.2"
      },
      {
        query: "Locate Belsize Mews deed covenants",
        title: "7 Belsize Mews deed summary",
        body:
          "Rolling six-month break option allows service before " +
          "30 June 2027. Service charge caps remain linked to " +
          "RPI with annual reconciliation due in October.",
        source: "Cited: Mews_Deed.pdf \u00b7 p.7 Cl.4.4"
      },
      {
        query: "Show 2027 diary deadlines",
        title: "Three key 2027 dates extracted",
        body:
          "15 January 2027 (surveyor walkthrough), 31 March 2027 " +
          "(18 Fitzjohns Yard break notice), and 29 September 2027 " +
          "(44 Heath Street rent review at \u00a394,000 p.a.).",
        source: "Extracted from 3 cited PDFs \u00b7 Draft .ics ready"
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
    summaryLabel: "HUMAN SIGN-OFF GATE",
    summaryText:
      "3 Items Awaiting Sign-Off \u00b7 Nothing Sent Automatically",
    greeting: "Good evening. Your calm morning briefing is ready.",
    greetingSub: "Urgent trust calls and deadlines surfaced before 08:00.",
    placeholderDone: "Ask a follow-up on tomorrow's briefing...",
    statusIndex: "Overnight inbox & family trust ledger",
    recentThreads: [
      {
        query: "Review family trust liquidity",
        title: "Combined cash buffer ahead of call",
        body:
          "Sterling and Euro call accounts cover Thursday's " +
          "\u20ac640,000 Nordic Infra Fund IV notice with comfortable " +
          "working headroom remaining across both custodians.",
        source: "Local treasury sheet \u00b7 Illustrative"
      },
      {
        query: "Check Belsize Gallery endorsement",
        title: "Transit endorsement awaiting signature",
        body:
          "\u00a3250,000 fine-art courier endorsement verified for " +
          "NSI Gold vehicle requirements. Alarm certificate expiry " +
          "is flagged for 15 January 2027.",
        source: "Cited: Policy_Endorsement_09.pdf \u00b7 Draft ready"
      },
      {
        query: "Open 14 Willow Mews chain notes",
        title: "Exchange brought forward to Thu 16:00",
        body:
          "Five verified items are already cleared. Only fresh " +
          "proof of funds, the omitted EICR PDF, and the lender " +
          "valuation letter remain outstanding.",
        source: "Chain tracker (WM-14) \u00b7 Draft chaser staged"
      },
      {
        query: "Inspect the 42 filed routine emails",
        title: "42 overnight confirmations filed silently",
        body:
          "Bank statements, trade-settlement confirmations, and " +
          "newsletters were categorised into local folders so " +
          "only three actionable decisions await you at 08:00.",
        source: "Local inbox rules \u00b7 Nothing deleted"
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
    summaryLabel: "CALDICOTT & UK GDPR",
    summaryText:
      "Zero Patient Data Leaves The Room \u00b7 Sign-Off Required",
    greeting: "Good morning, Doctor. Private clinic admin ready.",
    greetingSub:
      "Letters, bundles and insurer checks run strictly on-site.",
    placeholderDone: "Ask a follow-up on Mr Bramwell or Q4 fees...",
    statusIndex: "2,140-page bundle & Q4 remittance ledger",
    recentThreads: [
      {
        query: "Open insurer fee reconciliation",
        title: "Q4 remittance gap: \u00a31,480 across 3 codes",
        body:
          "Three theatre settlements reimbursed at lower OPCS fee " +
          "bands than agreed on your published consultant rate " +
          "card. Polite query draft awaits secretary review.",
        source: "Local remittance CSV \u00b7 Illustrative"
      },
      {
        query: "Review pending GP dictation letters",
        title: "2 GP referral replies awaiting sign-off",
        body:
          "Draft post-clinic letters are formatted on clinic " +
          "letterhead with follow-up dates and standard leaflets. " +
          "Consultant approval is required before release.",
        source: "Caldicott-aligned draft folder \u00b7 Zero cloud"
      },
      {
        query: "Check theatre list & pre-auth",
        title: "Next week's theatre list complete",
        body:
          "All four booked procedures carry confirmed insurer " +
          "pre-authorisation codes and signed consent copies in " +
          "the local encrypted clinic folder.",
        source: "On-site clinic diary \u00b7 Illustrative"
      },
      {
        query: "Show clinic secretary queue",
        title: "3 administrative actions queued locally",
        body:
          "One insurer shortfall note, one missing-MRI solicitor " +
          "chaser, and one GP reply are staged for morning review " +
          "with zero external cloud processing.",
        source: "Clinic vault queue \u00b7 Human sign-off gate"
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
        label: "Want me to help you reduce currency exposure?",
        title: "Currency exposure breakdown (FY 2025/26)",
        body:
          "83.4% of revenue (\u00a32,066,160) was billed outside Sterling " +
          "\u2014 led by USD (45.1%), EUR (23.5%), and NOK (14.7%). Moving " +
          "renewal invoices to quarterly GBP collars or matching EUR " +
          "supplier outgoings cuts unhedged FX swings by roughly \u00a31.4m.",
        source: "Derived from 14 local invoices \u00b7 Illustrative example"
      },
      {
        label: "Compare margin by currency vs. last year",
        title: "Margin by currency vs. prior year",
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
        title: "3 diary reminders staged locally",
        body:
          "Calendar alerts prepared for 15 January 2027 (surveyor check), " +
          "31 March 2027 (18 Fitzjohns Yard break notice), and 29 " +
          "September 2027 (44 Heath Street \u00a394,000 p.a. rent review). " +
          "Nothing is written to Outlook until approved.",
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
          "the omitted EICR PDF attachment, and the formal lender " +
          "valuation letter.",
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
    demoLabel: "Inspect voice-to-letter demo \u2192",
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
