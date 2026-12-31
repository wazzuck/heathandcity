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

  const stage = opener.querySelector(".cinema-opener__stage");
  const pauseIcon = pauseBtn
    ? pauseBtn.querySelector(".cinema-icon-pause")
    : null;
  const playIcon = pauseBtn
    ? pauseBtn.querySelector(".cinema-icon-play")
    : null;
  let userPaused = false;
  let posterFallbackActive = false;
  let posterCycleTimer = null;

  const headlineEl = document.getElementById("cinema-headline");
  const headlineBeats = headlineEl
    ? headlineEl.querySelectorAll("[data-headline-beat]")
    : [];
  const exploreCue = document.getElementById("cinema-explore-cue");
  const exploreCueLabel = exploreCue
    ? exploreCue.querySelector(".cinema-explore-cue__label")
    : null;

  const portraitMq = window.matchMedia(
    "(max-width: 720px), (max-aspect-ratio: 3/4)"
  );

  const fallbackScene = {
    id: "city-office",
    desktopPoster: "img/hero-office-poster-desktop.webp?v=29",
    mobilePoster: "img/hero-office-poster-mobile.webp?v=29",
    desktopVideo: "img/hero-office-desktop.mp4?v=29",
    mobileVideo: "img/hero-office-mobile.mp4?v=29",
    alt:
      "Sunlit City of London executive office with a bespoke " +
      "dark-bronze and fluted smoked-walnut local AI appliance " +
      "on a walnut desk against a City of London skyline view",
    headlines: [
      "Local private AI on your desk.",
      "Instant answers.",
      "Nothing leaves your office."
    ]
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

  // All five Two-Shot Architectural Cinema videos share one cadence.
  const DEFAULT_BEAT_TIMINGS = { b1: 3.7, b2: 7.4, z: 5.5 };
  const SCENE_BEAT_TIMINGS = {
    "city-office": { b1: 3.75, b2: 8.25, z: 6.25 }
  };
  let activeTimings = DEFAULT_BEAT_TIMINGS;

  // Open every video on local private AI, then two unique selling points.
  function applySceneHeadlines(targetScene) {
    const sid = targetScene && targetScene.id ? targetScene.id : "";
    activeTimings = SCENE_BEAT_TIMINGS[sid] || DEFAULT_BEAT_TIMINGS;
    const lines =
      targetScene &&
      Array.isArray(targetScene.headlines) &&
      targetScene.headlines.length >= 3
        ? targetScene.headlines
        : fallbackScene.headlines;
    headlineBeats.forEach((beat, idx) => {
      const textEl = beat.querySelector(".cinema-headline__text");
      if (textEl && lines[idx]) {
        textEl.textContent = lines[idx];
      }
    });
  }

  function setActiveBeat(beatIndex) {
    headlineBeats.forEach((beat, idx) => {
      beat.classList.toggle("is-active", idx === beatIndex);
    });
  }

  function syncHeadline(currentTime, isEnded) {
    if (!headlineEl || !headlineBeats.length) return;
    headlineEl.classList.remove("is-hidden");
    let beatIndex = 0;
    if (isEnded || currentTime >= activeTimings.b2) {
      beatIndex = 2;
    } else if (currentTime >= activeTimings.b1) {
      beatIndex = 1;
    }
    setActiveBeat(beatIndex);
    // Keep short-phone fade guard aligned with scene zoom completion.
    headlineEl.classList.toggle(
      "is-zoomed",
      isEnded || currentTime >= activeTimings.z
    );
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
    let step = 0;
    headlineEl.classList.remove("is-hidden");
    headlineEl.classList.remove("is-zoomed");
    setActiveBeat(step);
    posterCycleTimer = window.setInterval(() => {
      step = (step + 1) % headlineBeats.length;
      setActiveBeat(step);
    }, 2800);
  }

  // Once finished, the entire animation acts as the "Find out more" control.
  function syncEndState() {
    const isEnded = Boolean(video.ended) && !posterFallbackActive;
    if (exploreCue && exploreCueLabel) {
      exploreCue.classList.toggle("is-continue", isEnded);
      exploreCueLabel.textContent = isEnded
        ? "Find out more"
        : "Explore Heath & City";
    }
    if (stage) {
      stage.classList.toggle("is-ended", isEnded);
      if (isEnded) {
        stage.setAttribute("title", "Find out more");
      } else {
        stage.removeAttribute("title");
      }
    }
  }

  if (stage && exploreCue) {
    stage.addEventListener("click", () => {
      if (video.ended && !posterFallbackActive) {
        exploreCue.click();
      }
    });
  }

  function revealVideo() {
    stopPosterHeadlineCycle();
    video.classList.add("is-ready");
  }

  function fallbackToPoster() {
    posterFallbackActive = true;
    video.style.display = "none";
    if (pauseBtn) pauseBtn.hidden = true;
    syncEndState();
    startPosterHeadlineCycle();
  }

  const replayLinks = document.querySelectorAll(".hero-replay-link");
  replayLinks.forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      window.scrollTo({ top: 0, behavior: reducedMotion ? "auto" : "smooth" });
      userPaused = false;
      posterFallbackActive = false;
      video.style.display = "";
      if (pauseBtn) pauseBtn.hidden = false;
      video.currentTime = 0;
      video.play().catch(fallbackToPoster);
      syncHeadline(0, false);
      syncEndState();
      syncButtonUI();
    });
  });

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

  applySceneHeadlines(currentScene);
  syncHeadline(0, false);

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

    // 3. Synchronise selector buttons, headline, cue, and follow-up bridge.
    applySceneHeadlines(next);
    syncSceneButtons(next.id);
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
  syncHeadline(0, false);
  syncEndState();
  syncButtonUI();
}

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
 * Step 9b: Self-paced interactive hardware tour ("Inside the Hardware").
 * Synchronises image hotspots, feature cards, caption text, and step arrows.
 */
function initHardwareTour() {
  const section = document.getElementById("hardware-tour");
  if (!section) return;

  const CAPTIONS = [
    {
      label: "01 · 100% Offline Local AI:",
      text: " Runs directly on your desk with zero cloud accounts or external data transmission."
    },
    {
      label: "02 · Always Up-to-Date Security:",
      text: " Hardened, encrypted storage with curated security updates managed in person."
    },
    {
      label: "03 · Reads Emails, Documents & Transcripts:",
      text: " Plain-English answers across Outlook, PDFs, Word drafts, and call transcripts with exact citations."
    },
    {
      label: "04 · Quiet, Client-Owned Hardware:",
      text: " Installed in person in London and owned outright with zero monthly AI fees."
    }
  ];

  const hotspots = Array.from(
    section.querySelectorAll(".hw-hotspot[data-hw-step]")
  );
  const cards = Array.from(
    section.querySelectorAll(".hw-step-card[data-hw-step]")
  );
  const captionEl = document.getElementById("hw-tour-caption");
  const counterEl = document.getElementById("hw-tour-counter");
  const prevBtn = document.getElementById("hw-tour-prev");
  const nextBtn = document.getElementById("hw-tour-next");
  if (!cards.length) return;

  let activeIdx = 0;

  function render(idx) {
    activeIdx = ((idx % CAPTIONS.length) + CAPTIONS.length) % CAPTIONS.length;
    hotspots.forEach((el) => {
      const match = Number(el.getAttribute("data-hw-step")) === activeIdx;
      el.classList.toggle("is-active", match);
      el.setAttribute("aria-pressed", match ? "true" : "false");
    });
    cards.forEach((el) => {
      const match = Number(el.getAttribute("data-hw-step")) === activeIdx;
      el.classList.toggle("is-active", match);
      el.setAttribute("aria-pressed", match ? "true" : "false");
    });
    if (captionEl && CAPTIONS[activeIdx]) {
      captionEl.textContent = "";
      const strong = document.createElement("strong");
      strong.textContent = CAPTIONS[activeIdx].label;
      captionEl.appendChild(strong);
      captionEl.appendChild(document.createTextNode(CAPTIONS[activeIdx].text));
    }
    if (counterEl) {
      counterEl.textContent = `${activeIdx + 1} of ${CAPTIONS.length}`;
    }
  }

  hotspots.concat(cards).forEach((el) => {
    el.addEventListener("click", () => {
      render(Number(el.getAttribute("data-hw-step")));
    });
  });
  if (prevBtn) {
    prevBtn.addEventListener("click", () => render(activeIdx - 1));
  }
  if (nextBtn) {
    nextBtn.addEventListener("click", () => render(activeIdx + 1));
  }
  render(0);
}

/**
 * Step 9c: Wire the sticky desktop left section rail (.home-rail) so it
 * mirrors /features/'s index rail. Hides over the intro cinema film and
 * footer, and tracks the active section deterministically as the reader
 * scrolls.
 */
function initHomeRail() {
  const rail = document.querySelector(".home-rail");
  if (!rail) return;

  const links = Array.from(rail.querySelectorAll('a[href^="#"]'));
  if (!links.length) return;

  const items = links
    .map((link) => {
      const href = link.getAttribute("href") || "";
      const id = href.slice(1);
      const el = id ? document.getElementById(id) : null;
      return el ? { id, el, link } : null;
    })
    .filter(Boolean);
  if (!items.length) return;

  const sheet = document.getElementById("top");
  const footer = document.querySelector(".site-footer");
  let activeId = "";
  let rafPending = false;

  // 1. Update the highlighted rail link and aria-current attribute.
  function setActive(nextId) {
    if (!nextId || nextId === activeId) return;
    activeId = nextId;
    items.forEach(({ id, link }) => {
      const isMatch = id === activeId;
      link.classList.toggle("is-active", isMatch);
      if (isMatch) {
        link.setAttribute("aria-current", "location");
      } else {
        link.removeAttribute("aria-current");
      }
    });
  }

  // 2. Toggle rail visibility between the Warm Paper sheet and footer, then
  // pick the section closest to the reading line.
  function syncVisibilityAndActive() {
    rafPending = false;
    const vh = window.innerHeight || document.documentElement.clientHeight;
    const sheetTop = sheet ? sheet.getBoundingClientRect().top : 0;
    const footerTop = footer ? footer.getBoundingClientRect().top : Infinity;
    const show = sheetTop <= vh * 0.55 && footerTop > vh * 0.68;
    rail.classList.toggle("is-visible", show);

    const scrollBottom =
      (window.scrollY || window.pageYOffset || 0) + vh;
    const maxScroll = document.documentElement.scrollHeight;
    if (scrollBottom >= maxScroll - 24) {
      setActive(items[items.length - 1].id);
      return;
    }

    let current = items[0].id;
    const readingLine = vh * 0.42;
    for (let i = 0; i < items.length; i += 1) {
      if (items[i].el.getBoundingClientRect().top <= readingLine) {
        current = items[i].id;
      }
    }
    setActive(current);
  }

  function scheduleSync() {
    if (rafPending) return;
    rafPending = true;
    window.requestAnimationFrame(syncVisibilityAndActive);
  }

  // 3. Mirror /features/'s IntersectionObserver hook alongside scroll sync.
  if (typeof window.IntersectionObserver === "function") {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = entry.target.getAttribute("id");
            if (id) setActive(id);
          }
        });
      },
      { rootMargin: "-40% 0px -40% 0px" }
    );
    items.forEach(({ el }) => observer.observe(el));
  }

  // 4. Listen passively to scroll/resize and run once on boot (so readers
  // with reduced motion enabled see the rail immediately).
  window.addEventListener("scroll", scheduleSync, { passive: true });
  window.addEventListener("resize", scheduleSync, { passive: true });
  syncVisibilityAndActive();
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

  // 4. Initialise enquiry form, cinema opener, hardware tour, rail,
  // and bridge.
  initConsultationBuilder();
  initCinemaOpener();
  initHardwareTour();
  initHomeRail();
  initFollowupBridge();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", bootstrapApp);
} else {
  bootstrapApp();
}
