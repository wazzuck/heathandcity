# Repository-Local Guidelines for AI Coding Agents (Heath & City)

> Repository-specific rules and project facts for `heathandcity`.
> Shared Artificial Intelligence (AI) coding agent rules live in the
> golden master, `../vunderland/settings/AGENTS.md`; this repository's
> `AGENTS.md` is a pointer to that file and holds no rules of its own.
> Keep all `heathandcity`-specific rules here; common cross-repo rules
> belong in the golden master, never in this file or in `AGENTS.md`.
> Where this file refines or extends a common policy, both apply; if
> there is a conflict, stop and ask the operator.

---

## 1. Repository-specific policies

These four rules were carried out of the old in-repository copy of
`AGENTS.md`, where they were policies 15 to 18. Policies 1 to 14 of
that copy matched the golden master exactly, so the golden master now
supplies them. Renumbering below is local to this file.

1. **Use British Professional English at all times** (refines golden
   master policy 15, which covers customer-facing text only; this
   rule is stricter and covers everything).
   - This site and repository must at all times use British
     Professional English conventions for all customer-facing copy,
     User Interface (UI) text, marketing copy, documentation, code
     comments, and docstrings (for example: "summarisation",
     "prioritisation", "categorisation", "customisation",
     "synchronise", "dialogue", "colour", "behaviour", "licence" for
     noun, "practice" for noun, "modelling", "centre", "programme").
   - Tone must remain institutional, understated, authoritative, and
     professionally tailored for senior partners and principals.
   - Code identifiers, external library Application Programming
     Interface (API) names, protocol constants or JSON keys specified
     by external standards remain verbatim.
   - When drafting or editing Graphical User Interface (GUI) copy,
     prompts, reports, documentation or commit messages, standardise
     on British Professional English spelling, grammar, and idioms at
     all times without exception.

2. **Mandatory offline counterpart for all system improvements.**
   - Whenever an enhancement, capability, intelligence builder or
     feature is found (including capabilities that leverage online
     tools, web research or external APIs), an offline implementation
     must also be found, architected, implemented, and rigorously
     tested.
   - The appliance must remain 100% operational, self-contained, and
     capable of fulfilling its intelligence functions in a completely
     air-gapped, offline environment.
   - Any external web intelligence gathered during research or
     enrichment must be crystallised and persisted into local offline
     storage (for example SQLite fact stores, episodic databases or
     vector indices) so subsequent operations execute
     deterministically without live internet connectivity.
   - Verify that both the online enrichment pipeline and the
     sovereign offline counterpart pass all regression tests and
     verification gates.

3. **Delegate long-running jobs to a subagent.**
   - If a job will occupy the session for minutes or more (a full
     test suite, a large refactor, a build, a migration, a bulk edit,
     or extended research), launch it as a subagent rather than
     running it in the main session.
   - The main session is the operator's channel: it must stay
     responsive so the operator can keep working while the job runs.
   - Say in one line that the job was delegated and what it will do,
     then move on to other work. Do not sit idle waiting for it.
   - The subagent owns the job end to end. Give it the full task, the
     files it may touch, and the checks it must run, so it follows
     the same rules as this file.
   - When the subagent reports back, inspect its diff and run the
     checks yourself under the golden master's policy 14 before
     treating the job as done.
   - Delegate only whole, self-contained jobs. Never split one file
     or one change between the main session and a subagent.

4. **Never commit private or personal data (binding mandate).**
   - This repository is published on a public remote. Treat every
     commit as permanent and world-readable: Git history cannot be
     edited cheaply once pushed, and public hosts retain unreachable
     objects until they are purged on request.
   - Never stage, commit or push any of the following, in any branch
     or any point in history:
     - Personal data of identified or identifiable living individuals
       under the United Kingdom (UK) General Data Protection
       Regulation (UK GDPR): names paired with roles or biographies,
       dates of birth, photographs, home or work addresses, personal
       telephone numbers, personal email addresses, national
       identifiers (for example General Medical Council (GMC)
       reference numbers, NHS numbers, National Insurance numbers).
     - Client or third-party business records: correspondence,
       dossiers, rosters, contact lists, financial records, medical
       or patient data, contract drafts.
     - Credentials and secrets: passwords, Application Programming
       Interface (API) keys, OAuth client secrets, access tokens,
       refresh tokens, private keys, certificate files, connection
       strings.
     - Machine-local operational data: virtual environments, vector
       indexes, parsed document stores, caches, logs, and anything
       under `~/practice-vault-data/`.
   - Working rules that keep the mandate true:
     1. Review `git diff --cached` line by line before every commit;
        read the content, not only the file names.
     2. Add ignore rules to `.gitignore` in the same change that
        introduces any new local data directory.
     3. Run `scripts/verify_no_private_data.py` before every commit
        and in Continuous Integration (CI); a hit blocks the commit.
     4. Sample documents committed for tests must be synthetic,
        clearly fictional, and must not reproduce a real person,
        practice or client.
     5. Credentials live outside the repository (for example
        `~/vunderland/keys/`) and are referenced by path, never by
        value.
   - If private data is ever found in history: stop immediately, tell
     the operator, rotate any credential involved, and propose a
     history rewrite (`git filter-repo`) plus a support request to the
     host to purge cached copies. Do not attempt the rewrite without
     explicit operator approval.
   - This mandate applies to this repository's website code,
     documentation, commit messages, and branch names alike. The
     appliance code lives in its own repository (`datavault`) and
     carries the same mandate as its `AGENTS.local.md` policy 4.

5. **Hero film plate consistency rules (binding).**
   - Any session adding, replacing, cropping, upscaling or
     compositing any hero film plate (an `upscaled_4x/`
     master or hero geometry in `scripts/build_hero_demo.py`)
     must read and follow
     `docs/HERO_IMAGE_CONSISTENCY_RULES.md` in full before
     editing, and must follow its MUST rules without
     exception.
   - The session must remeasure the builder constants in
     the same commit as any master change, so constants
     never go stale against the pixels they describe.
   - The session must run
     `python3 scripts/verify_hero_image_consistency.py`
     and pass it before committing. A failing checker
     blocks the commit; fix the cause, not the checker.
   - The session must record the rebuild and verification
     evidence in `docs/HERO_VIDEO_PIPELINE.md` and in
     `STATUS.md` in the same change.

---

## 2. Project facts (Heath & City)

1. **Language & Tone (Strict British Professional English):** This
   site and every page in this repository must at all times use
   British Professional English conventions across all
   customer-facing copy, HTML headings, body paragraphs, code
   comments, and documentation without exception (for example: "-ise"
   endings like "organise", "prioritise", "customise"; "colour",
   "behaviour", "centre", "programme", "licence" for noun, "practice"
   for noun; and adverbial "in person" without a hyphen). American
   English spellings or idioms are defects and will fail verification.
2. **Target Audience:** Established boutique professional practices,
   senior partners, King's Counsel (KC), medical consultants, and
   principals across North West (NW) London and The City.
3. **Core Tech:** Static HTML5/CSS3/ES6 JavaScript, Three.js, WebGPU
   with WebGL and 2D Canvas fallbacks, zero server or COOP/COEP
   dependencies.
4. **AI Discoverability & LLM Policy (`llms.txt`, `llms-full.txt`,
   JSON-LD):** Whenever services, target verticals, pricing,
   credentials, or core technical claims are added, modified, or
   removed from `index.html` or `js/config.js`, the corresponding
   Artificial Intelligence (AI) crawler files (`llms.txt` and
   `llms-full.txt`) and the JSON-LD structured data block in
   `index.html` must be updated in the same change. Search crawlers,
   AI assistants, and Large Language Models (LLMs) rely on these
   documents as their canonical ground truth; stale AI documentation
   is a defect.
5. **Commercial Sale & Legal Verification**
   (`scripts/verify_legal_compliance.py`): This software is
   engineered for commercial sale and deployment to regulated
   solicitors, King's Counsel (KC), and medical consultants. Every
   session adding features, APIs, or dependencies must run
   `scripts/verify_legal_compliance.py` to confirm zero copyleft
   licensing contamination (GPL/AGPL), strict 100% on-premises UK
   GDPR sovereignty, preservation of Legal Professional Privilege,
   and NHS Caldicott information governance compliance.
6. **Verified Interaction Catalogue:** The Practice Vault keeps
   `docs/VERIFIED_INTERACTIONS.md` and
   `scripts/verify_interactions.py` as its tested contract. Whenever a
   capability, route, model or supported phrasing changes, update both
   in the same commit and run the checker against the live appliance.
   A stale catalogue is a defect; the next session will trust it.
7. **Deployment Profession Pack**: The Practice Vault serves one
   practice per appliance and selects one pack from
   `~/practice-vault/backend/app/professions.py`. The choice is
   recorded in `~/practice-vault-data/profession.json`. A pack changes
   interpretation and vocabulary only, never a permission, route or
   outbound action. Update the pack, its test, its evaluation and the
   verified interaction catalogue in the same commit.
8. **Three-Axis Classification**: The Practice Vault classifies a
   message by stored type, optional lifecycle stage and pack topic.
   The axes are independent; never make a topic a child of a type.
   Human labels are a calibration set, not the production classifier.
   Do not store topic or stage labels until the 200-label, 80 per cent
   topic gate passes.
9. **Offline cold start and privacy**: Every new capability must have
   a fully offline path. `scripts/bootstrap_practice.py` builds an
   archive from local files; `scripts/active_learning.py` selects a
   small review queue; `PRACTICE_VAULT_OFFLINE=1` enforces
   loopback-only egress; and `scripts/privacy_audit.py --strict` is
   the deployment gate. Never make a cloud service a runtime
   dependency.
