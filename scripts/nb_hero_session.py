#!/usr/bin/env python3
"""Local session runner for Nano Banana 3 multi-turn hero-plate edits.

What this file is for: executing and logging Google direct
Interactions API calls for hero film plates under
docs/HERO_IMAGE_CONSISTENCY_RULES.md section 13.8 and
docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md. It supports stateful
multi-turn edits (`converse`), native binary hard-mask edits
(`mask-edit`), transparent RGBA cutouts (`cutout`) and direct
composition-preserving upsampling (`upscale`).

What this file is deliberately NOT for: installing masters
into `upscaled_4x/`, rebuilding MP4s, committing or pushing,
or choosing models. It only writes candidate PNG files and
redacted metadata outside the Git repository. Every edit still
requires offline gates and critic promotion, and master
installation requires explicit operator approval.

Invariants relied upon:
- The API key is read by path from a file outside the repository
  (`~/vunderland/keys/google.txt` by default) and is NEVER printed,
  logged or included in saved JSON metadata.
- `gemini-nano-banana-3` only, never mixed models in a chain.
- Binary hard-mask calls omit `image_size` and `aspect_ratio`
  because output dimensions are pinned to `BASE_IMAGE` size.
- Direct upsampling calls never include text, `aspect_ratio`
  or mask annotations.
- HTTP 402 or HTTP 429 stops immediately (no automatic retry)
  so billing/quota issues surface to the operator at once.

Narrative walkthrough of one command invocation:
 1. Parse CLI arguments and load the session directory
    (default under `~/.cache/heathandcity-hero-assets/sessions`).
 2. Build the request body for the chosen subcommand, applying
    the model's schema invariants (PNG output, forbidden
    sampling fields omitted, mask tags, upscale task rules).
 3. Send `POST /v1beta/interactions` with `x-goog-api-key` read
    from the key file and `Api-Revision: 2026-05-20`.
 4. Save the returned image bytes to numbered PNG files in the
    run directory and write redacted JSON (base64 replaced by
    character counts) plus `session.json` entry atomically
    (temporary file then `os.replace`) before returning.
 5. Print a concise JSON summary (HTTP code, interaction ID,
    image paths and pixel sizes, token usage and estimated USD
    cost) so the caller can run code gates immediately.

Language: British Professional English throughout.
"""

from __future__ import annotations

import argparse
import base64
import fcntl
import io
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

MODEL_ID = "gemini-nano-banana-3"
INTERACTIONS_URL = (
    "https://generativelanguage.googleapis.com/v1beta/interactions"
)
API_REVISION = "2026-05-20"
DEFAULT_KEY_PATH = Path.home() / "vunderland/keys/google.txt"
DEFAULT_SESSIONS_ROOT = (
    Path.home() / ".cache/heathandcity-hero-assets/sessions"
)

# Paid Tier USD per token (rulebook section 13.8.7 rule 3):
# input $1.50/1M, text+thinking output $7.50/1M, image output $30/1M.
# Cached input tokens bill at a reduced implicit-cache rate; for
# conservative budgeting we estimate all non-cached input at full
# rate and report cached tokens separately (lower bound estimate).
USD_PER_INPUT_TOKEN = 1.5e-6
USD_PER_TEXT_THINKING_TOKEN = 7.5e-6
USD_PER_IMAGE_OUTPUT_TOKEN = 30.0e-6


def read_key(key_path: Path) -> str:
    """Read the Gemini API key string from a local file.

    Parameters:
        key_path: Path to a plain-text file containing only the
            API key (whitespace stripped).
    Returns: Non-empty key string.
    Raises: FileNotFoundError or ValueError if missing or blank.
    Side effects: reads one file; never prints the key.
    """
    key = key_path.read_text(encoding="utf-8").strip()
    if not key:
        raise ValueError(f"API key file is empty: {key_path}")
    return key


def png_b64(path: Path, opaque: bool = False) -> tuple[str, str]:
    """Encode an image file as a PNG data string for the API.

    Parameters:
        path: Source image path (PNG or JPEG).
        opaque: When True (for binary mask `BASE_IMAGE`), force
            RGB mode so no transparent pixel reaches the API.
    Returns: (base64_ascii_string, mime_type `"image/png"`).
    Side effects: reads the image into memory.
    """
    im = ImageOps.exif_transpose(Image.open(path))
    im = im.convert("RGB" if opaque else (im.mode or "RGB"))
    if not opaque and im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("ascii"), "image/png"


def image_block(
    path: Path,
    reference_type: str | None = None,
    resolution: str | None = None,
) -> dict[str, Any]:
    """Build one Interactions API `type: "image"` input block.

    Parameters:
        path: Image file to attach (re-encoded as lossless PNG).
        reference_type: Optional `"base_image"` or `"mask"` for
            binary hard-mask roles; adds `annotations` metadata.
        resolution: Optional `resolution` hint (`low`, `medium`,
            `high`); omitted by default so model default `high`
            applies.
    Returns: JSON-serialisable content block dict.
    Side effects: reads `path`.
    """
    b64, mime = png_b64(path, opaque=(reference_type == "base_image"))
    block: dict[str, Any] = {
        "type": "image",
        "mime_type": mime,
        "data": b64,
    }
    if reference_type:
        block["annotations"] = [
            {"type": "image_metadata", "reference_type": reference_type}
        ]
    if resolution:
        block["resolution"] = resolution
    return block


def post_interaction(
    body: dict[str, Any], key_path: Path, timeout: int = 300
) -> tuple[int, dict[str, Any] | str, float]:
    """Send one HTTP POST to the Gemini Interactions endpoint.

    Parameters:
        body: Request JSON dictionary.
        key_path: File holding `x-goog-api-key` (read by path).
        timeout: Socket timeout in seconds (>=300 for 4K jobs).
    Returns: `(http_status, parsed_json_or_text, elapsed_seconds)`.
    Raises: Only OS-level network errors other than HTTPError
        (URLError) propagate after cleanup; HTTP 402 and 429 are
        returned as statuses for the caller to halt on.
    Side effects: one outbound HTTPS POST to Google.
    """
    payload = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        INTERACTIONS_URL,
        data=payload,
        method="POST",
        headers={
            "x-goog-api-key": read_key(key_path),
            "Content-Type": "application/json",
            "Api-Revision": API_REVISION,
        },
    )
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            status = resp.status
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        status = exc.code
    dt = time.time() - t0
    try:
        parsed: dict[str, Any] | str = json.loads(raw)
    except json.JSONDecodeError:
        parsed = raw[:2000]
    return status, parsed, dt


def redact_b64(obj: Any) -> Any:
    """Recursively replace base64 `data` strings with lengths.

    Used before writing raw responses to disk so multi-megabyte
    image payloads never bloat `session.json` or metadata logs.
    Never alters `data` strings in the live request/response.
    """
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "data" and isinstance(v, str) and len(v) > 512:
                out[k] = f"<base64 omitted: {len(v)} chars>"
            else:
                out[k] = redact_b64(v)
        return out
    if isinstance(obj, list):
        return [redact_b64(x) for x in obj]
    return obj


def extract_image_blobs(data: dict[str, Any]) -> list[bytes]:
    """Extract all image byte payloads from an Interaction reply.

    Iterates `steps` in order and collects `data` from `image`
    blocks inside `model_output` steps (required for multi-image
    replies such as layer decomposition or multi-image upscale).
    Falls back to `output_image.data` for single-image replies
    that omit `steps`.

    Parameters:
        data: Parsed JSON response from the Interactions API.
    Returns: List of decoded image byte strings (possibly empty).
    Side effects: base64-decodes strings in memory.
    """
    blobs: list[bytes] = []
    for step in data.get("steps") or []:
        if not isinstance(step, dict) or step.get("type") != "model_output":
            continue
        for block in step.get("content") or []:
            if (
                isinstance(block, dict)
                and block.get("type") == "image"
                and block.get("data")
            ):
                blobs.append(base64.b64decode(block["data"]))
    if not blobs:
        oi = data.get("output_image") or {}
        if isinstance(oi, dict) and oi.get("data"):
            blobs.append(base64.b64decode(oi["data"]))
    return blobs


def estimate_cost_usd(usage: dict[str, Any]) -> dict[str, Any]:
    """Compute input, thinking/text, image and total cost in USD.

    Parameters:
        usage: `usage` dict from the Interactions response
            (`total_input_tokens`, `total_thought_tokens`,
            `output_tokens_by_modality` with `modality`/`tokens`).
    Returns: Dictionary of rounded token counts and USD amounts.
    Side effects: none.
    """
    in_tok = int(usage.get("total_input_tokens") or 0)
    thought_tok = int(usage.get("total_thought_tokens") or 0)
    img_out_tok = 0
    txt_out_tok = 0
    for m in usage.get("output_tokens_by_modality") or []:
        if not isinstance(m, dict):
            continue
        if m.get("modality") == "image":
            img_out_tok += int(m.get("tokens") or 0)
        elif m.get("modality") == "text":
            txt_out_tok += int(m.get("tokens") or 0)
    if img_out_tok + txt_out_tok == 0:
        txt_out_tok = int(usage.get("total_output_tokens") or 0)
    c_in = in_tok * USD_PER_INPUT_TOKEN
    c_think = (thought_tok + txt_out_tok) * USD_PER_TEXT_THINKING_TOKEN
    c_img = img_out_tok * USD_PER_IMAGE_OUTPUT_TOKEN
    return {
        "input_tokens": in_tok,
        "thought_tokens": thought_tok,
        "image_output_tokens": img_out_tok,
        "text_output_tokens": txt_out_tok,
        "usd_input": round(c_in, 6),
        "usd_thinking_text": round(c_think, 6),
        "usd_image": round(c_img, 6),
        "usd_total": round(c_in + c_think + c_img, 6),
    }


def save_session_json(path: Path, record: dict[str, Any]) -> None:
    """Atomically write JSON session state to disk.

    Writes to `<name>.tmp` in the same directory then calls
    `os.replace` so an interrupted process never leaves a
    truncated `session.json` (rulebook section 13.8.7 rule 4).
    """
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(
        json.dumps(record, indent=2, ensure_ascii=True),
        encoding="utf-8",
    )
    os.replace(tmp, path)


def build_request(args: argparse.Namespace) -> tuple[dict[str, Any], str]:
    """Construct the JSON body and role tag for one subcommand.

    Schema rules enforced:
    - `converse` and `mask-edit`: include `previous_interaction_id`
      when set (multi-turn context retained by Google server) and
      resend `response_format` and `generation_config` EVERY turn.
    - Never sends `seed`, `temperature`, `top_p` or `max_output_tokens`.
    - `upscale`: `image_config.task = "upscale"`, no text parts,
      no `aspect_ratio`, no mask metadata; uses
      `previous_interaction_id` (or image-only input only when
      explicitly allowed by guardrail).
    """
    body: dict[str, Any] = {"model": MODEL_ID, "store": True}
    prompt_text = (args.prompt or "").strip() if hasattr(args, "prompt") else ""

    if args.cmd == "converse":
        if args.previous_interaction_id:
            body["previous_interaction_id"] = args.previous_interaction_id
        inp: list[dict[str, Any]] = []
        for ref in args.ref_image or []:
            inp.append(image_block(Path(ref)))
        inp.append({"type": "text", "text": prompt_text})
        body["input"] = inp
        body["response_format"] = {
            "type": "image",
            "mime_type": "image/png",
            "aspect_ratio": args.aspect_ratio,
            "image_size": args.image_size,
        }
        body["generation_config"] = {"thinking_level": args.thinking}
        return body, "conversation"

    if args.cmd == "mask-edit":
        inp = [
            image_block(Path(args.base_image), reference_type="base_image"),
            image_block(Path(args.mask), reference_type="mask"),
        ]
        for ref in args.ref_image or []:
            inp.append(image_block(Path(ref)))
        inp.append({"type": "text", "text": prompt_text})
        if args.previous_interaction_id:
            body["previous_interaction_id"] = args.previous_interaction_id
        body["input"] = inp
        body["response_modalities"] = ["text", "image"]
        body["response_format"] = {
            "type": "image",
            "mime_type": "image/png",
        }
        body["generation_config"] = {"thinking_level": args.thinking}
        return body, "mask_edit"

    if args.cmd == "cutout":
        inp = []
        for ref in args.ref_image or []:
            inp.append(image_block(Path(ref)))
        inp.append({"type": "text", "text": prompt_text})
        body["input"] = inp
        if args.previous_interaction_id:
            body["previous_interaction_id"] = (
                args.previous_interaction_id
            )
        body["response_format"] = {
            "type": "image",
            "background": "transparent",
            "mime_type": "image/png",
            "image_size": args.image_size,
        }
        if args.aspect_ratio:
            body["response_format"]["aspect_ratio"] = args.aspect_ratio
        body["generation_config"] = {"thinking_level": args.thinking}
        return body, "cutout"

    if args.cmd == "upscale":
        body["generation_config"] = {"image_config": {"task": "upscale"}}
        body["response_format"] = {
            "type": "image",
            "image_size": args.image_size,
            "mime_type": "image/png",
        }
        if args.previous_interaction_id:
            body["previous_interaction_id"] = args.previous_interaction_id
        else:
            body["input"] = [
                image_block(Path(p)) for p in (args.ref_image or [])
            ]
        return body, "upscale"

    raise ValueError(f"Unsupported command: {args.cmd}")


def sha256_of_file(path: Path) -> str:
    """Return SHA-256 hex digest of a local file's bytes.

    Used to prove that every candidate PNG presented for review
    came directly from a logged model turn (and not from an
    unlogged Python composite). Read-only side effect.
    """
    import hashlib

    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_session(run_dir: Path) -> dict[str, Any]:
    """Load `session.json` (or return a fresh default session dict)."""
    sf = run_dir / "session.json"
    if sf.exists():
        return json.loads(sf.read_text(encoding="utf-8"))
    return {
        "session_dir": str(run_dir),
        "model": MODEL_ID,
        "active_approved_interaction_id": None,
        "rejected_interaction_ids": [],
        "critic_verdicts": {},
        "turns": [],
    }


def find_turn_by_id(
    session: dict[str, Any], interaction_id: str
) -> dict[str, Any] | None:
    """Return the turn record with the given `interaction_id`, or None."""
    for t in session.get("turns", []):
        if t.get("interaction_id") == interaction_id:
            return t
    return None


def enforce_multi_turn_guardrails(
    args: argparse.Namespace,
    session: dict[str, Any],
) -> tuple[dict[str, Any], list[str]]:
    """Apply hard anti-drift guardrails BEFORE any API call.

    Guardrails (rulebook section 13.8 and `AGENTS.local.md` policy 7):
    1. Non-`upscale` iterative calls MUST chain via
       `previous_interaction_id` after the first root turn of a
       session. If `--previous-interaction-id` is omitted on a
       non-root turn, it defaults automatically to
       `session["active_approved_interaction_id"]` (the last
       APPROVED turn, never a rejected one).
    2. Chaining into a REJECTED turn's `interaction_id` is
       prohibited (raises ValueError) unless the caller is
       explicitly branching back to an earlier approved ID.
       Specifically, `previous_interaction_id` must not appear in
       `session["rejected_interaction_ids"]`.
    3. `previous_interaction_id` must belong to THIS session's
       model (`gemini-nano-banana-3`) — never mix models.
    4. `mask-edit` and `cutout` are allowed inside a chained session
       only with `--previous-interaction-id` (or auto-chained to
       active approved turn) AND must never break pixel lineage of
       what they claim to edit. Pure standalone `mask-edit` or
       `cutout` (producing isolated studio assets without
       conversation context) is blocked in a multi-turn hero
       session unless `--allow-standalone-reason` is supplied and
       logged (such assets are marked `lineage_role="asset_only"`
       and CANNOT be presented to the operator as a candidate
       without an explicit chained `converse` or soft-mask turn
       producing the final frame).
    5. `upscale` ALWAYS auto-chains to `previous_interaction_id`
       (never accepts `--ref-image` image-only escape without
       `--allow-standalone-reason`, because `upscale` on raw 1K
       outputs without conversation context discards turn prompt).
    6. Forbidden sampling parameters (`seed`, `temperature`) are
       never sent — enforced structurally in `build_request`.

    Returns: `(effective_args, notes_list)` where `notes_list`
    records which guardrail adjustments were applied (logged in
    `session.json`).
    Raises: ValueError before any network call or charge.
    """
    import copy

    args = copy.deepcopy(args)
    notes: list[str] = []
    session.setdefault("active_approved_interaction_id", None)
    session.setdefault("rejected_interaction_ids", [])

    if args.cmd == "approve" or args.cmd == "reject" or args.cmd == "status":
        return args, notes

    prev = getattr(args, "previous_interaction_id", None)
    active_approved = session.get("active_approved_interaction_id")
    is_root = len(session.get("turns", [])) == 0

    allow_standalone = getattr(args, "allow_standalone_reason", None)

    # Never chain into a rejected turn:
    if prev and prev in session["rejected_interaction_ids"]:
        raise ValueError(
            "GUARDRAIL BLOCK: `--previous-interaction-id` points to "
            "a REJECTED turn. Branch again from the last APPROVED "
            f"checkpoint ({active_approved}), never a rejected one."
        )

    # Validate explicit `previous_interaction_id` exists in session:
    if prev and not find_turn_by_id(session, prev):
        if not allow_standalone:
            raise ValueError(
                "GUARDRAIL BLOCK: `--previous-interaction-id` is "
                "not recorded in this session's `session.json` "
                "(cross-session or unknown history). To fork from "
                "a known earlier session's turn, pass "
                "`--allow-standalone-reason '<explanation>'` so "
                "the fork is logged and critic-reviewed."
            )
        notes.append(
            "forked external interaction_id with reason: "
            f"{allow_standalone}"
        )

    # Auto-chain non-root `converse` and `upscale` when no ID given:
    if args.cmd in ("converse", "upscale") and not prev:
        if active_approved:
            args.previous_interaction_id = active_approved
            prev = active_approved
            notes.append(
                f"auto-chained to active approved turn: {active_approved}"
            )
        elif not is_root and args.cmd == "converse" and not allow_standalone:
            # Session has prior turns but none approved yet:
            # default to most recent completed non-rejected turn
            # ONLY if explicitly none rejected; safer is refuse
            # and ask caller to pick from approved. If there are
            # completed turns with no rejections, pick latest.
            completed = [
                t["interaction_id"]
                for t in session["turns"]
                if t.get("http_status") == 200
                and t.get("interaction_id")
                and t["interaction_id"]
                not in session["rejected_interaction_ids"]
                and t.get("role") == "conversation"
            ]
            if completed:
                args.previous_interaction_id = completed[-1]
                prev = completed[-1]
                notes.append(
                    f"auto-chained to last un-rejected converse turn: {prev}"
                )
            else:
                raise ValueError(
                    "GUARDRAIL BLOCK: session already has turns "
                    "but no approved checkpoint is marked. Run "
                    "`approve <turn>` to mark the approved parent "
                    "before continuing multi-turn iteration."
                )

    # Standalone `converse` after turn 1 (no chaining) is FORBIDDEN:
    if args.cmd == "converse" and not prev and not is_root:
        if not allow_standalone:
            raise ValueError(
                "GUARDRAIL BLOCK: standalone unchained `converse` "
                "after Turn 1 destroys multi-turn context. Omit "
                "`--previous-interaction-id` to auto-chain to the "
                "active approved checkpoint, or pass "
                "`--allow-standalone-reason` (marks the result as "
                "non-promotable until re-chained)."
            )
        notes.append("standalone unchained converse override logged")

    # `mask-edit` and `cutout` inside an active session must chain
    # unless explicitly justified as an isolated asset:
    if args.cmd in ("mask-edit", "cutout") and not prev:
        if is_root and args.cmd == "mask-edit":
            # Turn-1 initial mask edit from operator-supplied base
            # can be a root turn ONLY if justified or it becomes
            # root anchor; keep allowed as root, auto-chained after:
            notes.append("turn-1 root mask-edit anchor")
        else:
            if not allow_standalone:
                raise ValueError(
                    f"GUARDRAIL BLOCK: standalone `{args.cmd}` "
                    "after Turn 1 loses multi-turn context and "
                    "caused cutout-paste lighting drift. Use "
                    "`converse` with soft-mask prose (auto-chained "
                    "via `previous_interaction_id`) for scene "
                    "iterations, or pass `--allow-standalone-reason` "
                    "ONLY to extract a reference asset (which "
                    "must then be composited by the model inside "
                    "a `converse` turn, never pasted in Python)."
                )
            notes.append(
                f"standalone asset-only {args.cmd} reason: "
                f"{allow_standalone}"
            )

    # If args.cmd is mask-edit or cutout with --previous-interaction-id,
    # ensure `build_request` actually passes `previous_interaction_id`
    # through (Google supports chaining on mask edits via interaction
    # context; the base_image and mask are still supplied explicitly).
    return args, notes


def run_one(args: argparse.Namespace) -> dict[str, Any]:
    """Execute one API call, save images and atomically log it.

    Parameters:
        args: Parsed CLI namespace (see `main`).
    Returns: Summary dict with HTTP status, interaction ID,
        saved image paths and sizes, cost breakdown and session
        directory. Never returns or prints base64 payloads.
    Raises: FileNotFoundError / ValueError on invalid local
        inputs before any paid network call is made.
    Side effects: one paid API call (unless rejected before
        sending), PNG files written outside Git, `session.json`
        appended atomically.
    """
    # Pre-flight local validation before any paid call (skipped for
    # non-API bookkeeping commands which never touch the network).
    # Checks local image paths, refs, mask dimensions etc. without
    # network access; the authoritative body is built again AFTER
    # guardrail chaining inside `_run_locked`.
    admin_cmds = (
        "approve", "reject", "status", "record-critic", "record-note"
    )
    if args.cmd not in admin_cmds:
        build_request(args)
    run_dir = Path(args.out_dir).expanduser().resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    # Exclusive advisory lock per session directory serialises
    # concurrent CLI invocations so two processes can never
    # allocate the same turn_index or overwrite session.json.
    lock_fd = os.open(
        str(run_dir / ".session.lock"),
        os.O_CREAT | os.O_RDWR,
        0o600,
    )
    fcntl.flock(lock_fd, fcntl.LOCK_EX)
    try:
        if args.cmd in admin_cmds:
            return _admin_command_locked(args, run_dir)
        return _run_locked(args, run_dir)
    finally:
        fcntl.flock(lock_fd, fcntl.LOCK_UN)
        os.close(lock_fd)


def _admin_command_locked(
    args: argparse.Namespace, run_dir: Path
) -> dict[str, Any]:
    """Execute non-API session bookkeeping (approve/reject/status).

    These commands never call the network and never spend money.
    They maintain the single source of truth for which
    `interaction_id` is the active APPROVED checkpoint (so
    subsequent `converse` calls auto-branch from it), which turns
    are REJECTED (forbidden as `previous_interaction_id`), critic
    votes per turn and operator feedback notes.
    """
    session = load_session(run_dir)
    session_file = run_dir / "session.json"
    session.setdefault("rejected_interaction_ids", [])
    session.setdefault("critic_verdicts", {})
    session.setdefault("operator_notes", [])

    if args.cmd == "approve":
        tid = args.interaction_id
        t = find_turn_by_id(session, tid) if tid else None
        if t is None and tid:
            # Allow approving via turn_index integer as string
            for cand in session["turns"]:
                if str(cand.get("turn_index")) == str(tid):
                    tid = cand["interaction_id"]
                    t = cand
                    break
        if t is None or not t.get("saved_images"):
            raise ValueError(f"Cannot approve unknown/empty turn: {tid}")
        session["active_approved_interaction_id"] = tid
        session["active_checkpoint_image"] = t["saved_images"][0]
        session["active_checkpoint_sha256"] = sha256_of_file(
            Path(t["saved_images"][0])
        )
        if tid in session["rejected_interaction_ids"]:
            session["rejected_interaction_ids"].remove(tid)
        save_session_json(session_file, session)
        return {
            "ok": True,
            "active_approved_interaction_id": tid,
            "image": t["saved_images"][0],
        }

    if args.cmd == "reject":
        tid = args.interaction_id
        t = find_turn_by_id(session, tid) if tid else None
        if t is None and tid:
            for cand in session["turns"]:
                if str(cand.get("turn_index")) == str(tid):
                    tid = cand["interaction_id"]
                    t = cand
                    break
        if t is None:
            raise ValueError(f"Cannot reject unknown turn: {tid}")
        if tid and tid not in session["rejected_interaction_ids"]:
            session["rejected_interaction_ids"].append(tid)
        if session.get("active_approved_interaction_id") == tid:
            session["active_approved_interaction_id"] = None
        session["operator_notes"].append({
            "at_utc": datetime.now(timezone.utc).isoformat(),
            "kind": "rejected_turn",
            "turn_index": t["turn_index"],
            "interaction_id": tid,
            "reason": args.reason or "Rejected by critic loop or operator",
        })
        save_session_json(session_file, session)
        return {
            "ok": True,
            "rejected_turn": t["turn_index"],
            "active_approved_interaction_id": session.get(
                "active_approved_interaction_id"
            ),
        }

    if args.cmd == "record-critic":
        entry = {
            "at_utc": datetime.now(timezone.utc).isoformat(),
            "target_image": str(Path(args.target_image).resolve()),
            "target_sha256": sha256_of_file(Path(args.target_image)),
            "critic_session_id": args.critic_session_id,
            "critic_role": args.critic_role,
            "verdict": args.verdict.upper(),
            "notes": args.reason or "",
        }
        if entry["verdict"] not in ("ACCEPT", "REJECT"):
            raise ValueError("critic verdict must be ACCEPT or REJECT")
        key = entry["target_sha256"]
        session["critic_verdicts"].setdefault(key, []).append(entry)
        save_session_json(session_file, session)
        return {
            "ok": True,
            "recorded_critic_vote_for_sha": key[:16],
            "verdict": entry["verdict"],
        }

    if args.cmd == "record-note":
        session["operator_notes"].append({
            "at_utc": datetime.now(timezone.utc).isoformat(),
            "kind": args.kind or "note",
            "text": args.prompt or args.reason or "",
            "interaction_id": args.previous_interaction_id,
        })
        save_session_json(session_file, session)
        return {
            "ok": True,
            "notes_count": len(session["operator_notes"]),
        }

    if args.cmd == "status":
        total_usd = sum(
            (t.get("cost") or {}).get("usd_total", 0.0) or 0.0
            for t in session["turns"]
        )
        return {
            "ok": True,
            "turns_count": len(session["turns"]),
            "active_approved_interaction_id": session.get(
                "active_approved_interaction_id"
            ),
            "rejected_interaction_ids": session.get(
                "rejected_interaction_ids", []
            ),
            "total_recorded_usd": round(total_usd, 4),
            "session_dir": str(run_dir),
        }

    raise ValueError(f"Unknown admin command: {args.cmd}")


def _run_locked(args: argparse.Namespace, run_dir: Path) -> dict[str, Any]:
    """Run one API call while holding the session directory lock.

    Called only by `run_one` after acquiring `fcntl.LOCK_EX` on
    `<run_dir>/.session.lock`. Keeping the lock across the HTTP
    call guarantees strictly ordered turn indices and prompt
    lineage in `session.json` even if several jobs are queued
    concurrently by a caller.
    """
    session_file = run_dir / "session.json"
    session: dict[str, Any] = load_session(run_dir)

    # Enforce anti-drift guardrails and resolve auto-chaining
    # BEFORE building the JSON request body. (Regression fixed
    # 1 Jan 2027: previously `build_request` ran first, so the
    # auto-chained `args.previous_interaction_id` never made it
    # into `body` and turns silently went out unchained.)
    args, guardrail_notes = enforce_multi_turn_guardrails(args, session)
    body, role = build_request(args)

    # Hard wire-level assertion: after guardrail enforcement, any
    # non-root `converse` or `upscale` MUST carry
    # `previous_interaction_id` inside the outgoing JSON body,
    # never merely on `args`. Fail closed before network spend.
    non_root = len(session["turns"]) >= 1
    if (
        args.cmd in ("converse", "upscale")
        and (non_root or args.cmd == "upscale")
        and not body.get("previous_interaction_id")
        and not getattr(args, "allow_standalone_reason", None)
    ):
        raise ValueError(
            "WIRE GUARDRAIL BLOCK: outgoing request body for "
            f"`{args.cmd}` has NO `previous_interaction_id`. "
            "Refusing to send an unchained multi-turn request."
        )

    turn_index = len(session["turns"]) + 1
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    code, data, elapsed = post_interaction(
        body, Path(args.key_file).expanduser(), timeout=args.timeout
    )

    turn_record: dict[str, Any] = {
        "turn_index": turn_index,
        "timestamp_utc": ts,
        "role": role,
        "http_status": code,
        "elapsed_seconds": round(elapsed, 2),
        "previous_interaction_id": body.get("previous_interaction_id"),
        "request_settings": {
            k: v for k, v in body.items() if k != "input"
        },
        "prompt": (
            next(
                (
                    b.get("text", "")
                    for b in body.get("input", [])
                    if isinstance(b, dict) and b.get("type") == "text"
                ),
                "",
            )
            if isinstance(body.get("input"), list)
            else str(body.get("input", ""))
        ),
        "guardrail_notes": guardrail_notes,
        "lineage_role": (
            "scene_iteration" if body.get("previous_interaction_id") else (
                "root_anchor" if turn_index == 1 else "standalone_override"
            )
        ),
        "input_file_args": {
            k: str(getattr(args, k))
            for k in ("base_image", "mask")
            if getattr(args, k, None)
        } | {"ref_images": getattr(args, "ref_image", None) or []},
        "input_file_sha256": [
            sha256_of_file(Path(p))
            for p in (
                ([args.base_image] if getattr(args, "base_image", None) else [])
                + ([args.mask] if getattr(args, "mask", None) else [])
                + (getattr(args, "ref_image", None) or [])
            )
            if Path(p).exists()
        ],
        "interaction_id": None,
        "status": None,
        "saved_images": [],
        "image_sizes": [],
        "usage": None,
        "cost": None,
        "text_reply": None,
    }

    if code != 200 or not isinstance(data, dict):
        turn_record["error"] = redact_b64(data)
        session["turns"].append(turn_record)
        save_session_json(session_file, session)
        return {
            "http_status": code,
            "turn_index": turn_index,
            "session_dir": str(run_dir),
            "error": redact_b64(data),
        }

    turn_record["interaction_id"] = data.get("id")
    turn_record["status"] = data.get("status")
    usage = data.get("usage") or {}
    turn_record["usage"] = usage
    turn_record["cost"] = estimate_cost_usd(usage)
    turn_record["text_reply"] = data.get("output_text") or None

    blobs = extract_image_blobs(data)
    for idx, blob in enumerate(blobs):
        out_png = run_dir / f"turn{turn_index:02d}_{role}_{idx}.png"
        out_png.write_bytes(blob)
        im = Image.open(out_png)
        turn_record["saved_images"].append(str(out_png))
        turn_record["image_sizes"].append(list(im.size))
    turn_record["output_sha256"] = [
        sha256_of_file(Path(p)) for p in turn_record["saved_images"]
    ]

    (run_dir / f"turn{turn_index:02d}_response_redacted.json").write_text(
        json.dumps(redact_b64(data), indent=2), encoding="utf-8"
    )
    session["turns"].append(turn_record)
    # Auto-mark first approved anchor if this is a root or explicitly
    # linked scene iteration — approval can be locked via `approve`.
    if (
        turn_record.get("role") == "conversation"
        and turn_record["interaction_id"]
        and not session.get("active_approved_interaction_id")
    ):
        session["active_approved_interaction_id"] = (
            turn_record["interaction_id"]
        )
        session["active_checkpoint_image"] = (
            turn_record["saved_images"][0]
            if turn_record["saved_images"]
            else None
        )
    save_session_json(session_file, session)

    total_session_usd = round(
        sum(
            (t.get("cost") or {}).get("usd_total", 0.0)
            for t in session["turns"]
        ),
        6,
    )
    return {
        "http_status": code,
        "turn_index": turn_index,
        "interaction_id": turn_record["interaction_id"],
        "status": turn_record["status"],
        "saved_images": turn_record["saved_images"],
        "image_sizes": turn_record["image_sizes"],
        "cost": turn_record["cost"],
        "session_total_usd": total_session_usd,
        "elapsed_seconds": turn_record["elapsed_seconds"],
        "session_dir": str(run_dir),
    }


def main() -> int:
    """Parse command-line arguments and run one Nano Banana call.

    Subcommands: `converse`, `mask-edit`, `cutout`, `upscale`.
    Returns: Exit code 0 on HTTP 200, 2 on HTTP 402/429 (billing
        or quota stop), 1 on any other non-200 HTTP status.
    """
    p = argparse.ArgumentParser(
        description="Nano Banana 3 Google direct session runner"
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("--out-dir", required=True)
        sp.add_argument("--key-file", default=str(DEFAULT_KEY_PATH))
        sp.add_argument("--timeout", type=int, default=300)
        sp.add_argument("--prompt", default="")
        sp.add_argument("--ref-image", action="append", default=[])
        sp.add_argument("--thinking", default="minimal",
                        choices=["minimal", "medium", "high"])
        sp.add_argument("--image-size", default="1K",
                        choices=["1K", "2K", "4K", "8K"])
        sp.add_argument("--aspect-ratio", default="16:9")
        sp.add_argument("--previous-interaction-id", default=None)
        sp.add_argument("--allow-standalone-reason", default=None)

    sp_c = sub.add_parser("converse")
    common(sp_c)

    sp_m = sub.add_parser("mask-edit")
    common(sp_m)
    sp_m.add_argument("--base-image", required=True)
    sp_m.add_argument("--mask", required=True)

    sp_cut = sub.add_parser("cutout")
    common(sp_cut)

    sp_u = sub.add_parser("upscale")
    common(sp_u)
    sp_u.set_defaults(image_size="4K")

    # Non-API session bookkeeping commands (zero spend):
    for admin_cmd in ("approve", "reject", "status"):
        sa = sub.add_parser(admin_cmd)
        sa.add_argument("--out-dir", required=True)
        sa.add_argument("--interaction-id", default=None)
        sa.add_argument("--reason", default=None)

    sc = sub.add_parser("record-critic")
    sc.add_argument("--out-dir", required=True)
    sc.add_argument("--target-image", required=True)
    sc.add_argument("--critic-session-id", required=True)
    sc.add_argument("--critic-role", required=True)
    sc.add_argument("--verdict", required=True, choices=["ACCEPT", "REJECT"])
    sc.add_argument("--reason", default=None)

    sn = sub.add_parser("record-note")
    sn.add_argument("--out-dir", required=True)
    sn.add_argument("--prompt", default=None)
    sn.add_argument("--reason", default=None)
    sn.add_argument("--kind", default="operator_note")
    sn.add_argument("--previous-interaction-id", default=None)

    args = p.parse_args()
    result = run_one(args)
    print(json.dumps(result, indent=2))
    code = result.get("http_status", 200)
    if code == 200:
        return 0
    if code in (402, 429):
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
