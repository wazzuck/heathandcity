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
  // Poster reference element for cold-load grouping geometry.
  // The markup is picture.cinema-opener__poster holding one img,
  // and the stylesheet gives the picture, its img, and the video
  // the same box rules (absolute, inset 0, full size) and the
  // same fitting rules (cover anchored at centre 46% normally,
  // contain anchored at the top on phones). The img can therefore
  // stand in for the video when the video is hidden by the
  // poster fallback; the picture element is the backup lookup.
  const posterImgEl = opener.querySelector(
    ".cinema-opener__poster img"
  );
  const posterEl =
    posterImgEl || opener.querySelector(".cinema-opener__poster");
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
  // Visually hidden film summary for assistive technology. The
  // visible headline and the video are both aria-hidden, so this
  // paragraph is the only spoken route to the film claims; its
  // text is kept in step with the scene in applySceneHeadlines.
  const headlineSrEl = document.getElementById("cinema-headline-sr");
  const exploreCue = document.getElementById("cinema-explore-cue");
  const exploreCueLabel = exploreCue
    ? exploreCue.querySelector(".cinema-explore-cue__label")
    : null;

  const portraitMq = window.matchMedia(
    "(max-width: 720px), (max-aspect-ratio: 3/4)"
  );

  // Mobile Act 1 headline grouping applies on phone viewports only.
  // Step 1: The media query below repeats the portrait query used
  // for the video source swap. It must stay in step with the
  // stylesheet rule that applies object-fit: contain and anchors
  // the video at the top on narrow or tall viewports, because the
  // geometry in syncAct1HeadlinePosition assumes that fitting.
  const headlineNearMq = window.matchMedia(
    "(max-width: 720px), (max-aspect-ratio: 3/4)"
  );

  // Step 2: Appliance box tops in finished mobile video pixels.
  // Each value is mob_hw_box[1] from TWO_SHOT_SCENES in
  // scripts/build_hero_demo.py, measured in the 1344-pixel-tall
  // mobile master and converted with 960 / 1344 into the finished
  // 540 by 960 mobile video. Keeping these numbers here and in
  // the builder in step matters: the consistency checker at
  // scripts/verify_hero_image_consistency.py verifies that the
  // two copies describe the same pixels.
    const ACT1_MOBILE_BOX_TOP_MP4 = {
    "city-office": 680.9,
    "canary-wharf-night": 729.11,
    "hampstead-garden": 728.57,
    "mayfair-evening": 749.46,
    "harley-street-clinic": 686.79
  };

  // Step 3: Appliance box tops in finished desktop video
  // pixels. Each value is hw_box[1] from TWO_SHOT_SCENES in
  // the builder, measured in the 756-pixel-tall desktop
  // logical frame and converted with 1440 / 756 into the
  // finished 2560 by 1440 desktop video. The city-office
  // and hampstead-garden values use the dead-space-trimmed
  // desktop boxes (31 December 2026). The consistency
  // checker asserts every value against the builder again.
    const ACT1_DESKTOP_BOX_TOP_MP4 = {
    "city-office": 973.37,
    "canary-wharf-night": 1044.29,
    "hampstead-garden": 1046.19,
    "mayfair-evening": 949.52,
    "harley-street-clinic": 888.1
  };

  // Box centre height fractions at frame 0 (mirrors builder
  // hw_box and mob_hw_box centres; checked for sync).
  const ACT1_PUSH_BOX_CY_DESKTOP = {
    "city-office": 0.7639,
    "canary-wharf-night": 0.7619,
    "hampstead-garden": 0.7589,
    "mayfair-evening": 0.7111,
    "harley-street-clinic": 0.7077
  };
  const ACT1_PUSH_BOX_CY_MOBILE = {
    "city-office": 0.7801,
    "canary-wharf-night": 0.7788,
    "hampstead-garden": 0.7756,
    "mayfair-evening": 0.7966,
    "harley-street-clinic": 0.7599
  };

  // Step 4: Desktop callout capital offset, in finished
  // desktop video pixels. In _apply_device_cue the lone-
  // appliance desktop layout anchors the stem 10 scaled
  // units above the box top, draws a 38-unit stem up to
  // the rule, then leaves a 10-unit gap below the rule
  // before the capitals: 58 scaled units in total. One
  // scaled unit is 2560 / 1440 finished pixels, and the
  // capital height measured with the builder font at a
  // 29-pixel size is 21 pixels, so the capital top sits
  // 58 * (2560 / 1440) + 21 = 124.11 pixels above the box
  // top, as drawn for the 2560 by 1440 desktop output.
  const DESKTOP_CALLOUT_CAP_OFFSET_MP4 = 124.11;

  // Step 5: Wake-fade windows in film seconds, each a
  // [fade start, fade end] pair. The held headline fades DURING
  // the Act 2 wake, while the monitor is still waking, so it
  // never sits white on white over the lit monitor, and it is
  // fully gone before the zoom and before the cursor and typing
  // interaction. Frame evidence at 24 frames per second in the
  // builder: on city-office the wake runs frames 96 to 113
  // (4.00 to 4.75 seconds) and the zoom starts at frame 114
  // (4.75 seconds), so the city window [4.21, 4.71] ends inside
  // the wake, before the zoom. On each other scene the wake
  // runs frames 88 to 103 (3.67 to 4.33 seconds) and the zoom
  // starts at frame 104 (4.33 seconds), so the shared window
  // [3.79, 4.29] likewise ends inside the wake. The checker
  // asserts these exact windows against this map.
  const ACT1_WAKE_FADE = {
    "city-office": [4.21, 4.71],
    "canary-wharf-night": [3.79, 4.29],
    "hampstead-garden": [3.79, 4.29],
    "mayfair-evening": [3.79, 4.29],
    "harley-street-clinic": [3.79, 4.29]
  };

  // Step 6: The baked-in mobile LOCAL AI callout sits above
  // the box top.
  // Its capital top is 75 finished-video pixels above the box
  // top: a 12-pixel stem anchor, plus a 36-pixel stem, plus an
  // 11-pixel gap below the rule, plus 16 pixels of capital
  // height, as drawn by _apply_device_cue in the hero builder.
  const CALLOUT_CAP_OFFSET_MP4 = 75;

  // Step 7: A ten-pixel breathing gap, in Cascading Style Sheets
  // (CSS) pixels, between the foot of the headline text and the
  // top of the LOCAL AI capitals. Ten keeps the two lines clearly
  // separate without leaving the headline stranded away from the
  // appliance box below.
  const HEADLINE_CALLOUT_GAP_PX = 10;

  // Step 8: Act 1 push-in breath maps, one per form
  // factor, copied from the per-scene act1_breath
  // (desktop) and mob_act1_breath (mobile) constants in
  // the builder. Every entry starts at 0.1304; the main
  // session may later finalise different breaths per
  // scene, in which case both maps and the builder must
  // move together. The builder crops a box-centred
  // window of (1 - breath * progress) of the frame with a
  // per-scene breath so each scene reaches its hero size. The
  // consistency checker asserts each map entry equals
  // the matching builder constant within 0.001.
    const ACT1_PUSH_BREATH_DESKTOP = {
    "city-office": 0.1304,
    "canary-wharf-night": 0.54,
    "hampstead-garden": 0.56,
    "mayfair-evening": 0.5,
    "harley-street-clinic": 0.5
  };
    const ACT1_PUSH_BREATH_MOBILE = {
    "city-office": 0.1304,
    "canary-wharf-night": 0.65,
    "hampstead-garden": 0.65,
    "mayfair-evening": 0.68,
    "harley-street-clinic": 0.75
  };

  // Step 9: Act 1 push-in window, copied from
  // ACT1_PUSH_START_FRAME and ACT1_PUSH_END_FRAME in the
  // builder: frames 0 to 68 at 24 frames per second, so the
  // push runs from frame 10 to 68 (completes at 2.833 s)
  // after a short establishing hold and then holds. The checker
  // asserts both frame numbers against the builder.
  const ACT1_PUSH_START_FRAME = 10;
  const ACT1_PUSH_END_FRAME = 68;
  const ACT1_PUSH_FPS = 24;

  // Step 10: Remember the last applied shift. The shift starts
  // at zero (the headline at its stylesheet place at the top)
  // and is only written again when it moves by more than half
  // a CSS pixel. While the push-in runs the stylesheet drops
  // the transform transition (the act1-pushing class), so
  // these writes track the moving box without lag; at the
  // hold the transition returns for viewport resizes. The
  // pending animation frame handle below drives those writes
  // during the push (step 11 of the sync helper): the
  // timeupdate event alone fires only a few times per
  // second, which would let the headline trail the box.
  let lastAct1Dy = 0;
  let act1PushRafId = null;

  const fallbackScene = {
    id: "city-office",
    desktopPoster: "img/hero-office-poster-desktop.webp?v=32",
    mobilePoster: "img/hero-office-poster-mobile.webp?v=32",
    desktopVideo: "img/hero-office-desktop.mp4?v=32",
    mobileVideo: "img/hero-office-mobile.mp4?v=32",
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
    // Keep the visually hidden film summary in step with the
    // scene, because the visible headline and the video are both
    // hidden from assistive technology. Each line loses its
    // trailing full stop before joining, so the sentence reads
    // cleanly, then the offline claim in the film is appended.
    if (headlineSrEl) {
      const spokenLines = lines.map((line) =>
        line.replace(/\.$/, "")
      );
      headlineSrEl.textContent =
        spokenLines.join(". ") + ". Local AI, offline.";
    }
  }

  // Read the vertical translation that the browser is actually
  // rendering on an element right now, in CSS pixels. The computed
  // transform is reported as a matrix: value six of a two-
  // dimensional matrix, or value fourteen of a three-dimensional
  // matrix, is the vertical translation. A value of "none", or an
  // unrecognised form, reads as zero shift.
  function readRenderedTranslateY(element) {
    if (!element) return 0;
    const computed = window.getComputedStyle(element).transform;
    if (!computed || computed === "none") return 0;
    const matrix3dMatch = computed.match(/matrix3d\(([^)]*)\)/);
    if (matrix3dMatch) {
      const parts3d = matrix3dMatch[1]
        .split(",")
        .map((part) => parseFloat(part));
      return Number.isFinite(parts3d[13]) ? parts3d[13] : 0;
    }
    const matrixMatch = computed.match(/matrix\(([^)]*)\)/);
    if (matrixMatch) {
      const parts = matrixMatch[1]
        .split(",")
        .map((part) => parseFloat(part));
      return Number.isFinite(parts[5]) ? parts[5] : 0;
    }
    return 0;
  }

  // Return the eased Act 1 push-in progress at a film time.
  // The argument filmTime is the video currentTime in
  // seconds. The result is 0 before the window, 1 at and
  // after the window end, and smootherstep-eased between,
  // exactly as _act1_push_zoom does in the builder for
  // frame index filmTime * 24, so the headline tracking
  // below mirrors the baked crop frame for frame. A
  // degenerate window would return 1, as in the builder.
  function act1PushProgressAt(filmTime) {
    if (ACT1_PUSH_END_FRAME <= ACT1_PUSH_START_FRAME) return 1;
    const frame = filmTime * ACT1_PUSH_FPS;
    const raw =
      (frame - ACT1_PUSH_START_FRAME) /
      (ACT1_PUSH_END_FRAME - ACT1_PUSH_START_FRAME);
    const u = Math.min(1, Math.max(0, raw));
    return u * u * u * (u * (u * 6 - 15) + 10);
  }

  // Hold the single opening headline just above the appliance
  // box: on phones for the whole film, and on wider viewports
  // through Act 1 until the wake fade ends. During the Act 1
  // push-in the spot tracks the rising box top (step 7
  // below); once the push completes it is one fixed spot
  // through the wake, so the text cannot move between the
  // end of Act 1 and Act 2 while grouped. The spot never
  // depends on the beat. The visible text while grouped is
  // always beat zero, measured below. The function takes no
  // arguments and has no return value. Its side effects are
  // limited to the act1-near-box and act1-pushing classes
  // and the --act1-headline-dy custom property on
  // headlineEl, plus the remembered last shift declared
  // above. It is a function declaration, so it hoists within
  // initCinemaOpener and every caller may use it freely.
  function syncAct1HeadlinePosition() {
    // Step 1: Without a headline element there is nothing to hold.
    if (!headlineEl) return;

    // Step 2: Find the beat-zero text, the one message shown on
    // phones. All beats share one stacked grid cell, and beat
    // zero is the active beat throughout the mobile film.
    const beatEl = headlineBeats && headlineBeats[0]
      ? headlineBeats[0]
      : null;
    const textEl = beatEl
      ? beatEl.querySelector(".cinema-headline__text")
      : null;

    // Step 3: Choose the grouping mode. Phone viewports group
    // for the whole film using the mobile map. Wider viewports
    // group only inside the desktop Act 1 window: while the
    // poster fallback is active (then there is no film time
    // and the poster plate is what is on screen), or from the
    // film start until this scene's wake fade end. The
    // reference element whose rectangle and fitting styles
    // drive the geometry is the video normally, but the poster
    // img while the poster fallback is active: then the video
    // is hidden, so its rectangle is meaningless, while the
    // poster plate shares the same stylesheet box and fitting
    // rules (cover anchored at centre 46% on desktop, contain
    // anchored at the top on phones) and groups the headline
    // correctly even on a cold poster-only load.
    const sceneId = currentScene && currentScene.id
      ? currentScene.id
      : "";
    const isMobileMode = headlineNearMq.matches;
    const fadeWindow =
      ACT1_WAKE_FADE[sceneId] || ACT1_WAKE_FADE["canary-wharf-night"];
    const inDesktopWindow =
      !isMobileMode &&
      (posterFallbackActive ||
        (!video.ended && video.currentTime < fadeWindow[1]));
    const boxTopMp4 = isMobileMode
      ? ACT1_MOBILE_BOX_TOP_MP4[sceneId]
      : ACT1_DESKTOP_BOX_TOP_MP4[sceneId];
    const calloutOffsetMp4 = isMobileMode
      ? CALLOUT_CAP_OFFSET_MP4
      : DESKTOP_CALLOUT_CAP_OFFSET_MP4;
    const refEl = posterFallbackActive ? posterEl : video;
    const applyNear = Boolean(
      (isMobileMode || inDesktopWindow) &&
        !headlineEl.classList.contains("is-hidden") &&
        refEl &&
        textEl &&
        boxTopMp4 !== undefined
    );

    // Step 3b: Act 1 push-in progress at this instant. The
    // poster fallback shows the still frame 0 plate, so the
    // progress there is 0 (no push-in in a still). Otherwise
    // the progress is the builder easing of the current film
    // time: moving while strictly between 0 and 1, and held
    // at 1 from the push end through the whip-pan and wake.
    const pushProgress = posterFallbackActive
      ? 0
      : act1PushProgressAt(video.currentTime || 0);
    const isPushing = !posterFallbackActive && pushProgress > 0 &&
      pushProgress < 1;

    // Step 4: When grouping does not apply, restore the stylesheet
    // place at the top, exactly once. Guarding on remembered state
    // means later timeupdate events write nothing, so the return
    // journey animates smoothly one time only. The one exception
    // is the poster fallback with no usable poster geometry
    // (step 3 then declines): the already-applied fixed spot is
    // simply kept until usable geometry returns.
    if (!applyNear) {
      if (posterFallbackActive && lastAct1Dy !== 0) {
        return;
      }
      if (
        lastAct1Dy !== 0 ||
        headlineEl.classList.contains("act1-near-box") ||
        headlineEl.classList.contains("act1-pushing")
      ) {
        headlineEl.classList.remove("act1-near-box");
        headlineEl.classList.remove("act1-pushing");
        headlineEl.style.setProperty("--act1-headline-dy", "0px");
        lastAct1Dy = 0;
      }
      return;
    }

    // Step 5: Measure where the reference picture actually sits
    // inside its element box. The cover fit scales by the larger
    // axis ratio and crops the overflow; any other fitting
    // (contain on phones) scales by the smaller ratio and
    // letterboxes. The coordinate space stays the finished
    // video for the active mode (540 by 960 on phones, 2560 by
    // 1440 on wider viewports), because the box top tabulated
    // above lives in that space: for the video element its own
    // reported dimensions are used when available, and for the
    // poster plate the same finished-video space is used,
    // which each poster shares, so the fraction mapping below
    // is identical either way.
    const vRect = refEl.getBoundingClientRect();
    const cs = window.getComputedStyle(refEl);
    const fallbackNW = isMobileMode ? 540 : 2560;
    const fallbackNH = isMobileMode ? 960 : 1440;
    const naturalW =
      refEl === video ? video.videoWidth || fallbackNW : fallbackNW;
    const naturalH =
      refEl === video ? video.videoHeight || fallbackNH : fallbackNH;
    const fitScale =
      cs.objectFit === "cover"
        ? Math.max(vRect.width / naturalW, vRect.height / naturalH)
        : Math.min(vRect.width / naturalW, vRect.height / naturalH);
    const dispW = naturalW * fitScale;
    const dispH = naturalH * fitScale;
    if (!(dispW > 0) || !(dispH > 0)) {
      // A zero-sized picture has no meaningful mapping, so leave
      // the headline exactly where it is (keeping any shift the
      // poster fallback had already applied, for example).
      return;
    }

    // Step 6: Read the vertical anchor of object-position. The
    // browser commonly reports percentages such as "50% 0%" for a
    // centre-top anchor, but keyword forms and pixel strings are
    // handled too. The exact keyword values quoted in code below
    // are external stylesheet values, reproduced verbatim. The
    // resulting fraction is clamped to the range 0 to 1. dispTop
    // is the offset of the picture top inside the element box.
    const posTokens = (cs.objectPosition || "")
      .trim()
      .toLowerCase()
      .split(/\s+/)
      .filter(Boolean);
    const verticalToken =
      posTokens.length >= 2 ? posTokens[1] : posTokens[0] || "";
    let verticalFraction = 0;
    if (verticalToken === "bottom") {
      verticalFraction = 1;
    } else if (verticalToken === "center") {
      verticalFraction = 0.5;
    } else if (verticalToken.endsWith("%")) {
      const pct = parseFloat(verticalToken);
      verticalFraction = Number.isFinite(pct) ? pct / 100 : 0;
    } else if (verticalToken.endsWith("px")) {
      const px = parseFloat(verticalToken);
      const usable = Number.isFinite(px) && vRect.height > 0;
      verticalFraction = usable ? px / vRect.height : 0;
    }
    verticalFraction = Math.min(1, Math.max(0, verticalFraction));
    const dispTop = (vRect.height - dispH) * verticalFraction;

    // Step 7: Move the tabulated frame 0 box top to this
    // instant under the builder push-in crop, then place the
    // callout capital top on screen and aim the headline foot
    // HEADLINE_CALLOUT_GAP_PX above it. The builder crop is
    // clamped inside the master; every scene box centre sits
    // below the clamp limit throughout the push, so the crop
    // is bottom-anchored: its top edge is (1 - scale) of the
    // frame height, with scale = 1 - breath * progress. The
    // pushed box top fraction is therefore the frame 0 top
    // fraction minus (1 - scale), divided by scale. At
    // progress 0 this returns the tabulated top unchanged.
    // The callout offset itself is drawn in finished-video
    // pixels after the crop resize, so it does not scale.
    // The mapping to screen is then linear: a finished-video
    // pixel row becomes the same fraction of the displayed
    // picture height, offset by the element top plus dispTop.
    // The breath is per scene and per form factor: the
    // isMobileMode flag from step 3 picks the mobile map
    // on phones and the desktop map elsewhere, falling
    // back to 0 (no push) for an unknown scene id.
    const pushBreath =
      (isMobileMode
        ? ACT1_PUSH_BREATH_MOBILE[sceneId]
        : ACT1_PUSH_BREATH_DESKTOP[sceneId]) || 0;
    const pushScale = 1 - pushBreath * pushProgress;
    const halfScale = pushScale / 2;
    const centreMap = isMobileMode
      ? ACT1_PUSH_BOX_CY_MOBILE
      : ACT1_PUSH_BOX_CY_DESKTOP;
    const centreFrac = centreMap[sceneId] || 0.8;
    const clampedCentre = Math.min(
      1 - halfScale,
      Math.max(halfScale, centreFrac)
    );
    const cropTopFrac = clampedCentre - halfScale;
    const pushedBoxTopMp4 =
      ((boxTopMp4 / naturalH - cropTopFrac) / pushScale) * naturalH;
    const localAiTopCss =
      vRect.top +
      dispTop +
      ((pushedBoxTopMp4 - calloutOffsetMp4) / naturalH) * dispH;
    const targetBottomCss = localAiTopCss - HEADLINE_CALLOUT_GAP_PX;

    // Step 8: Measure the beat-zero text now. Its rectangle already
    // includes the shifts being rendered at this instant: this
    // headline's own grouped translation, which may still be
    // travelling towards its target during the transform
    // transition, and the beat's own small entrance shift.
    // Subtracting the target shift lastAct1Dy would misread the
    // foot while a transition is in flight and the next write
    // would chase (and overshoot) the previous one. So subtract
    // the actually rendered translations, read from the computed
    // transforms, to recover the unshifted foot and top at every
    // instant; repeated measurements then cannot accumulate error.
    const priorShiftCss =
      readRenderedTranslateY(headlineEl) +
      readRenderedTranslateY(beatEl);
    const textRect = textEl.getBoundingClientRect();
    const baseBottomCss = textRect.bottom - priorShiftCss;
    let dy = targetBottomCss - baseBottomCss;

    // Step 9: Safety floor of 40 CSS pixels from the viewport top,
    // so the text can never be pushed off the top of a short
    // phone even if a future scene places its box very high.
    const minTextTopCss = 40;
    const shiftedTopCss = textRect.top - priorShiftCss + dy;
    if (shiftedTopCss < minTextTopCss) {
      dy += minTextTopCss - shiftedTopCss;
    }

    // Step 10: Apply on a real move, and always keep the
    // pushing class in step. A tolerance of half a CSS pixel
    // stops sub-pixel measuring jitter from rewriting the
    // shift on every timeupdate event; during the push the
    // target itself moves, so moves above the tolerance are
    // written each time, and the act1-pushing class (which
    // drops the transform transition in the stylesheet)
    // keeps those writes lag-free. At the hold the class is
    // removed and the transition returns, so a resize still
    // animates. The class check guarantees the grouped place
    // is entered on the first qualifying call.
    const needsClass = !headlineEl.classList.contains("act1-near-box");
    const movedEnough = Math.abs(dy - lastAct1Dy) > 0.5;
    const needsPushToggle =
      headlineEl.classList.contains("act1-pushing") !== isPushing;
    if (needsClass || movedEnough || needsPushToggle) {
      if (needsClass || movedEnough) {
        headlineEl.style.setProperty(
          "--act1-headline-dy",
          dy.toFixed(1) + "px"
        );
        lastAct1Dy = dy;
      }
      headlineEl.classList.add("act1-near-box");
      headlineEl.classList.toggle("act1-pushing", isPushing);
    }

    // Step 11: While the push-in is moving and the film is
    // playing, schedule the next animation frame so the
    // tracking above runs once per frame instead of only on
    // timeupdate events, which fire a few times per second
    // and would let the headline trail the rising box by
    // several pixels at peak push velocity. The loop stops
    // by itself at the hold (isPushing false), and a paused
    // film never starts it; playback, seeking and the
    // timeupdate path restart it through this same step.
    if (isPushing && !video.paused && act1PushRafId === null) {
      act1PushRafId = window.requestAnimationFrame(() => {
        act1PushRafId = null;
        syncAct1HeadlinePosition();
      });
    }
  }

  function setActiveBeat(beatIndex) {
    // Toggling with an explicit force value is idempotent: asking
    // for the already-active beat again changes no class list and
    // starts no transition, which matters on phones where beat
    // zero is requested on every timeupdate event.
    headlineBeats.forEach((beat, idx) => {
      beat.classList.toggle("is-active", idx === beatIndex);
    });
    // Keep the fixed grouping in step with the beat change. This
    // one call covers the timed video path, the direct calls made
    // during setup, and (through the branches of syncHeadline)
    // the grouped windows on phones and in desktop Act 1, where
    // beat zero never changes but the spot must still be held.
    syncAct1HeadlinePosition();
  }

  // Re-run the fixed grouping after a viewport resize. The resize
  // listener is passive because it never prevents the default
  // scrolling behaviour.
  function syncAct1FromActiveBeat() {
    syncAct1HeadlinePosition();
  }
  window.addEventListener("resize", syncAct1FromActiveBeat, {
    passive: true
  });

  // When the phone media query itself flips, recompute everything
  // deterministically from the current film time. Entering phone
  // viewports runs syncHeadline, which sets beat zero, opacity,
  // and the fixed spot. Leaving them clears the phone inline
  // opacity and grouped spot first, then runs the desktop
  // logic from the same film time, which re-groups beat zero
  // inside its Act 1 window with desktop geometry.
  function handleHeadlineNearChange() {
    if (!headlineNearMq.matches && headlineEl) {
      headlineEl.style.removeProperty("opacity");
      headlineEl.classList.remove("act1-near-box");
      headlineEl.classList.remove("act1-pushing");
      headlineEl.style.removeProperty("--act1-headline-dy");
      lastAct1Dy = 0;
    }
    syncHeadline(video.currentTime, Boolean(video.ended));
  }
  if (typeof headlineNearMq.addEventListener === "function") {
    headlineNearMq.addEventListener("change", handleHeadlineNearChange);
  }

  function syncHeadline(currentTime, isEnded) {
    if (!headlineEl || !headlineBeats.length) return;

    // Phone behaviour: ONE message in ONE fixed near-box spot for
    // the whole film, fading out before the interaction animation.
    // Step 1: Show beat zero ("Local private AI on your desk.")
    // throughout, and clear the hidden and zoomed states so they
    // can never fight the inline opacity set in step 3.
    if (headlineNearMq.matches) {
      headlineEl.classList.remove("is-hidden");
      headlineEl.classList.remove("is-zoomed");
      setActiveBeat(0);

      // Step 2: Take the fade window from ACT1_WAKE_FADE. The
      // text now fades during the Act 2 wake, while the monitor
      // is still waking, instead of during the later zoom: held
      // through the wake it overlapped the brightening monitor
      // white on white in some scenes. Each window ends inside
      // its wake and strictly before the zoom starts (see the
      // frame evidence at the map), and therefore also before
      // the cursor and typing interaction. An unknown scene id
      // falls back to the shared other-four window, which is
      // also the canary-wharf-night entry.
      const fade =
        ACT1_WAKE_FADE[currentScene.id] ||
        ACT1_WAKE_FADE["canary-wharf-night"];
      const fadeStart = fade[0];
      const hideEnd = fade[1];

      // Step 3: Compute opacity purely from the film time, so
      // seeking or replaying re-derives the same answer with no
      // remembered state to desynchronise. Before the fade the
      // text is fully shown; at and after the fade end (or once
      // the film has ended) it is fully hidden; inside the fade
      // a smoothstep curve eases between the two. The poster
      // fallback keeps the text fully shown, because there the
      // film time does not describe what is on screen.
      let opacity;
      if (posterFallbackActive) {
        opacity = 1;
      } else if (isEnded || currentTime >= hideEnd) {
        opacity = 0;
      } else if (currentTime <= fadeStart) {
        opacity = 1;
      } else {
        const rawU = (currentTime - fadeStart) / (hideEnd - fadeStart);
        const fadeU = Math.min(1, Math.max(0, rawU));
        opacity = 1 - fadeU * fadeU * (3 - 2 * fadeU);
      }
      headlineEl.style.opacity = opacity.toFixed(3);

      // Step 4: Hold the fixed near-box spot. setActiveBeat above
      // already applied it; applying it again here makes the
      // phone contract explicit at this call site, and the half-
      // pixel tolerance in the helper means the second call
      // writes nothing during ordinary playback.
      syncAct1HeadlinePosition();
      return;
    }

    // Desktop behaviour: beat zero grouped near the box through
    // Act 1, fading during the wake; the timed top beats resume
    // at the fade end (step 3 below).
    // Step 1 (desktop): the poster fallback keeps beat zero
    // static in its grouped spot with full opacity. A poster
    // has no film time to derive a fade from, and the cycle
    // starter below declines to cycle beats while the fallback
    // is active, so the grouped headline simply rests over the
    // still Act 1 plate until the film can play.
    if (posterFallbackActive) {
      headlineEl.classList.remove("is-hidden");
      headlineEl.classList.remove("is-zoomed");
      setActiveBeat(0);
      headlineEl.style.opacity = "1.000";
      syncAct1HeadlinePosition();
      return;
    }

    // Step 2 (desktop): inside the wake fade window, hold beat
    // zero grouped near the box and fade it with the same
    // smoothstep the phone branch uses, over the same
    // ACT1_WAKE_FADE windows (see the frame evidence at that
    // map). The fade end is after b1 on every scene (city
    // 3.75 before 4.71; the other four 3.7 before 4.29), so at
    // the fade end step 3 still lands on beat 1, never beat 0.
    const deskFade =
      ACT1_WAKE_FADE[currentScene.id] ||
      ACT1_WAKE_FADE["canary-wharf-night"];
    const deskFadeStart = deskFade[0];
    const deskFadeEnd = deskFade[1];
    if (!isEnded && currentTime < deskFadeEnd) {
      headlineEl.classList.remove("is-hidden");
      headlineEl.classList.remove("is-zoomed");
      setActiveBeat(0);
      let deskOpacity;
      if (currentTime <= deskFadeStart) {
        deskOpacity = 1;
      } else {
        const deskRawU =
          (currentTime - deskFadeStart) /
          (deskFadeEnd - deskFadeStart);
        const deskU = Math.min(1, Math.max(0, deskRawU));
        deskOpacity = 1 - deskU * deskU * (3 - 2 * deskU);
      }
      headlineEl.style.opacity = deskOpacity.toFixed(3);
      syncAct1HeadlinePosition();
      return;
    }

    // Step 3 (desktop): at or after the fade end, run the
    // original timed top-beat behaviour below. This is a
    // deliberate timing shift from the pre-grouping desktop
    // cadence: beat 1 previously appeared at b1 during the
    // wake; now beat 0 holds and fades through the wake, and
    // beat 1 takes over at the top for the zoom, with beat 2
    // after b2 as before.
    // Desktop and other wide viewports: clear any mobile inline
    // styles left over from a media-query change, exactly once,
    // then run the original timed-beat behaviour unchanged.
    if (headlineEl.style.opacity) {
      headlineEl.style.removeProperty("opacity");
    }
    if (
      lastAct1Dy !== 0 ||
      headlineEl.classList.contains("act1-near-box") ||
      headlineEl.classList.contains("act1-pushing")
    ) {
      headlineEl.classList.remove("act1-near-box");
      headlineEl.classList.remove("act1-pushing");
      headlineEl.style.removeProperty("--act1-headline-dy");
      lastAct1Dy = 0;
    }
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
    // Whenever grouping is active over a poster — every phone
    // fallback, and the desktop fallback whose static Act 1
    // plate carries the grouped beat zero — keep the single
    // fixed message static in its spot (the grouping helper
    // measures the poster plate geometry while the video
    // stays hidden), so no beat cycling takes place. Cycling
    // beats over a still plate would move the reader's eye
    // between focal points for no gain, and on desktop it
    // would show later beats at the near-box spot over a
    // plate that depicts only the opening beat's moment.
    if (headlineNearMq.matches || posterFallbackActive) {
      headlineEl.style.opacity = "1";
      setActiveBeat(0);
      syncAct1HeadlinePosition();
      return;
    }
    // Reduced motion shows beat zero statically and never
    // cycles: motion-sensitive readers asked for stillness, and
    // this opener has in fact already returned early under
    // reduced motion above, so this guard keeps the intent
    // explicit if that early return ever changes.
    if (reducedMotion) {
      setActiveBeat(0);
      return;
    }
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
    // The pause button deliberately stays visible here. While
    // the video is paused its handler retries video.play(),
    // whose failure simply re-enters this fallback idempotently,
    // and syncButtonUI labels the button Play in that state, so
    // the reader keeps a working transport control. Hiding the
    // only control while the poster beats cycle would strand
    // the reader with moving content and no way to act on it.
    syncButtonUI();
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
