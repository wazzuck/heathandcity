# Handoff: Get usable Google AI credits working in OpenCode

## Goal (confirm which path the user wants)
A) Use Gemini as a coding model inside OpenCode (provider auth), OR
B) Call the Gemini API (e.g. Nano Banana image / text models) from the user's
own coded app.
The billing/credit setup below is common to both. Do not assume; ask if
unclear.

## User's Google credits (from Billing > Credits page, pasted by user)
1. **Welcome credit — £228.80, 100% remaining**
   - Credit ID: `FreeTrial:Credit-01D38A-8D5748-06D15B`
   - 30 December 2026 – 1 April 2027, one-time, "Certain usage; see terms for
     free trial", Net pricing.
   - **NOT usable for AI APIs**: Welcome/free-trial credit is explicitly
     excluded from Gemini API in AI Studio, and for signups/upgrades on/after
     16 Nov 2026 also from Gemini platform/Vertex AI, partner
     models-as-a-managed-API, and Google Antigravity. The user's credit
     started 30 Dec 2026, so both exclusions apply.
   - It CAN pay for other eligible Google Cloud infra (Compute Engine, Cloud
     Run/Functions, GKE, Cloud Storage, BigQuery, Cloud SQL, Firestore,
     Spanner, Bigtable, Pub/Sub, Cloud Build, etc.), including beyond
     always-free limits, until expiry. While still a non-billable Free Trial
     account: no GPUs, Marketplace, quota increases, Windows Server VMs, or
     VMware Engine. Upgrading to paid unlocks access to more products but
     remaining credit still only covers eligible products and still expires
     after 90 days from signup.

2. **Google Developer Program premium benefit - CREDIT_TYPE_MONTHLY — £7.63,
   100% remaining**
   - Credit ID starts: `f72e517d-1827-` (user's paste was truncated; full
     ID/end date/scope unknown — ask user to check the Usage scope and End
     date columns if needed).
   - This is the $10/mo Google AI Pro monthly credit type (£7.63 ≈ $10).
     **Eligible** for paid Gemini API keys in AI Studio Playground/Build and
     in the user's own apps/external tools. Each monthly grant lasts 12
     months, rolling.
   - Conditions: claim/link it to a Cloud Billing account (AI Studio "Claim
     monthly credits" flow, or https://me.developers.google.com/benefits); use
     a paid API key from a project linked to that billing account; on Prepay,
     a paid Prepay balance > $0 is required first (minimum $5 purchase shown
     in UI at https://aistudio.google.com/billing) — eligible promo credits
     are then consumed BEFORE prepaid cash, and pause when Prepay hits $0
     (requests then fail HTTP 402 until topped up).
   - Only the primary subscriber's personal @gmail.com account can claim; not
     Google Workspace, not AI Plus, not family members.

## Existing API keys (suffixes only; never ask for full keys)
- `...YUmw` — project `gen-lang-client-0014299905` — created Oct 7, 2026 —
  **Billing Tier: Free tier**
- `...brlg` — project `gen-lang-client-0926776002` — created Mar 23, 2026 —
  **Billing Tier: Free tier**
- Page footnote: list only shows keys for projects imported into AI Studio;
  import other projects to manage their keys.
- Key point already explained: these keys work today ONLY on free quota. The
  £7.63 credit will not be consumed until a project is upgraded to paid (Tier
  1). Billing tier/prepay status is at project/billing-account level and keys
  inherit it.

## Remaining steps to make the £7.63 credit usable
1. Confirm at https://aistudio.google.com/billing that the £7.63 shows under
   "eligible GCP credits" on the intended billing account (claim it first via
   AI Studio claim flow / Developer Program benefits if not).
2. AI Studio > Projects (https://aistudio.google.com/projects): pick one
   existing free project (recommend the Oct 7 one) and click **Set up
   billing** under Billing Tier. Choose the EXISTING billing account holding
   the £7.63 credit (do not create a new one, or the credit won't follow).
   Complete the Prepay prompt if shown (min $5). Free -> Tier 1 usually takes
   effect instantly; verify the project no longer says "Free tier".
   - If the credit's project/billing account is not listed, use **Import
     projects** on the Projects page first, then Set up billing on the
     imported project.
3. Safer (cleaner than reusing): create a fresh API key in the now-paid
   project at https://aistudio.google.com/api-keys .
4. Path A (OpenCode): run `/connect` in the OpenCode TUI -> **Gemini API key**
   -> paste the paid key in the TUI only. Then `/models` and pick a
   `google/gemini-...` model (start with a Flash model for a cheap test; the
   £7.63 burns fast on Pro/Carbon agent loops). Do NOT use "Sign in with
   Google AI Ultra" — that is a separate plan allowance under unpaid/logging
   terms and does not consume this credit. OpenCode config/auth reloads live;
   `/reload` forces reload, no restart needed.
   - Local machine note: `opencode auth list` shows "Gemini API key —
     GEMINI_API_KEY — environment". So either replace the `GEMINI_API_KEY` env
     var (in the shell launching OpenCode) with the paid key, or unset it so
     the stored `/connect` credential is used — otherwise OpenCode may send a
     free-tier key and never touch the credit. Google models are already
     available locally (`opencode models | grep google` lists many, e.g.
     gemini-3.1-pro-preview, gemini-4-carbon).
   - Path B (own app): set `GEMINI_API_KEY` to the paid key in the app's
     secret/env management; never commit it.
5. Verify: send one tiny prompt, then check https://aistudio.google.com/usage
   and /billing — eligible promo credit should decrease while the $5 Prepay
   stays untouched until promo runs out. If instead free quota/prepay drops,
   the key/project is linked to the wrong billing account.

## Other relevant context from this conversation
- Image model question that started this: absolute best quality (Dec 2026,
  Artificial Analysis) is GPT Image 2.6 Sunburst (max), Elo 1265, ~$0.211/1K
  image; best quality/value compromise is Google Nano Banana 3, Elo 1214 (#5),
  $33.60/1k images ($0.034/img, batch half). If the user's coding project
  calls an image model, that is paid Gemini API usage and the same credit
  rules above apply.
- Chrome automation was attempted and failed: Chrome was not running with
  remote debugging (stale DevToolsActivePort from 8 Dec; no DISPLAY in agent
  shell). The user therefore pasted credit/key info manually. Do not try to
  access the user's Google account; the user must do all sign-in, payment,
  credit-claim, and key-copying in their own browser.
- Where things live: balance/buy credits/auto-reload
  https://aistudio.google.com/billing ; usage
  https://aistudio.google.com/usage ; projects
  https://aistudio.google.com/projects ; API keys
  https://aistudio.google.com/api-keys ; general Cloud promo credits
  https://console.cloud.google.com/billing/credits ; Developer Program
  benefits https://me.developers.google.com/benefits .
- Important distinction: topping up a regular Cloud Billing postpay account
  does NOT fund the separate AI Studio Prepay balance; buy credits in AI
  Studio Billing.

## Safety rules for the next AI
- NEVER ask the user to paste a full API key, payment details, or passwords in
  chat. Suffixes (`...YUmw`) and project names are enough to identify keys.
- Read-only guidance only for billing; user performs claim/prepay/key creation
  themselves.
- If stuck, check in order: (1) Billing Tier on Projects page still "Free
  tier"?, (2) £7.63 visible under eligible GCP credits on that billing
  account?, (3) Prepay balance > $0?, (4) OpenCode using env key vs stored
  paid key?
