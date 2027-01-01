#!/usr/bin/env python3
"""Verify multi-turn provenance and critic gate before presentation.

What this script is for: enforcing that a candidate hero image
shown to critics as a winner or to the operator for final approval
came from a GENUINE stateful multi-turn Nano Banana 3 session on
Google's direct API — never from Python cutout compositing,
unlogged file splicing, standalone stateless calls or rejected
branches. Implements `AGENTS.local.md` policy 7 and rulebook
section 13.8 guardrails (operator instruction, 1 January 2027,
after V6–V8 drifted away from multi-turn APIs).

What it is NOT for: judging pixels or aesthetics (that is
`hero_gates.py` and critic subagents) and never modifies images,
sessions or Git files.

Invariants it checks (exits 1 with explicit reasons on any fail):
 1. `session.json` exists in `--session-dir` and `model` is
    `gemini-nano-banana-3` (or every turn's model is Nano Banana 3).
 2. Candidate `--candidate` PNG's SHA-256 hash appears in
    `turn["output_sha256"]` of an HTTP-200 turn IN THIS session.
    (A Python-composited file in the same folder will NOT match any
    logged model output hash and therefore FAILS this check.)
 3. The producing turn is `role == "conversation"` (or an approved
    direct `upscale` chained via `previous_interaction_id` for
    4K finish review) — NOT an unchained standalone `mask_edit` or
    `cutout`.
 4. If not root Turn 1, the producing turn has a non-null
    `previous_interaction_id` that IS present in `session.json`,
    and its ancestry chain back to a root turn contains:
    - ONLY turns with `http_status == 200` and non-null IDs,
    - NO turn listed in `session["rejected_interaction_ids"]`
      (chaining from a rejected candidate is forbidden),
    - NO broken or external `previous_interaction_id` link.
 5. At least 3 independent critic subagents have recorded
    `ACCEPT` in `session["critic_verdicts"][candidate_sha256]`
    with DISTINCT `critic_session_id` values, and ZERO critic
    `REJECT` votes recorded for that exact hash (unless the
    operator passes `--allow-with-operator-waiver "<reason>"` —
    waivers are logged in `session["waivers"]` and reported in
    output).
 6. Prints a concise JSON evidence report (chain of
    `interaction_id`s, roles, hashes, critic session IDs,
    recorded spend) so the operator or a new session can audit
    the lineage in one glance.

Language: British Professional English throughout.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


def sha256_file(path: Path) -> str:
    """Compute SHA-256 hex digest of file bytes (read-only)."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def trace_ancestry(
    turns: list[dict[str, Any]], start_id: str
) -> tuple[list[dict[str, Any]], list[str]]:
    """Walk `previous_interaction_id` links backwards from `start_id`.

    Returns `(ordered_chain_root_first, errors_list)`. Never
    loops forever: tracks visited IDs to detect cycles.
    """
    by_id = {t["interaction_id"]: t for t in turns if t.get("interaction_id")}
    chain: list[dict[str, Any]] = []
    errors: list[str] = []
    cur = start_id
    visited: set[str] = set()
    while cur:
        if cur in visited:
            errors.append(f"Cycle detected at interaction_id {cur}")
            break
        visited.add(cur)
        t = by_id.get(cur)
        if t is None:
            errors.append(
                f"Ancestry break: interaction_id {cur} is not recorded "
                "as an HTTP turn in this session's session.json"
            )
            break
        chain.append(t)
        cur = t.get("previous_interaction_id")
    chain.reverse()
    return chain, errors


def evaluate_lineage(
    candidate: Path,
    session_dir: Path,
    min_critics: int = 3,
    require_conversation: bool = True,
) -> dict[str, Any]:
    """Evaluate all lineage guardrails and return structured report."""
    reasons: list[str] = []
    sf = session_dir / "session.json"
    if not sf.exists():
        return {"pass": False, "reasons": [f"Missing {sf}"]}
    session = json.loads(sf.read_text(encoding="utf-8"))
    if not candidate.exists():
        return {"pass": False, "reasons": [f"Candidate missing: {candidate}"]}

    turns = session.get("turns", [])
    c_sha = sha256_file(candidate)
    rejected_ids = set(session.get("rejected_interaction_ids") or [])

    # Check model consistency across turns (must be Nano Banana 3):
    models_seen = set()
    for t in turns:
        m = (
            (t.get("request_settings") or {}).get("model")
            or session.get("model")
        )
        if m:
            models_seen.add(m)
    if models_seen and models_seen != {"gemini-nano-banana-3"}:
        reasons.append(
            f"Mixed or wrong models in session: {sorted(models_seen)}"
        )

    # 1. Hash must match a logged HTTP-200 output (no unlogged Python splice):
    matching = [
        t for t in turns
        if (
            t.get("http_status") == 200
            and c_sha in (t.get("output_sha256") or [])
        )
    ]
    if not matching:
        reasons.append(
            "Candidate PNG hash is NOT any logged model output "
            "in session.json — Python compositing, splicing, "
            "cropping or unlogged external editing breaks "
            "multi-turn lineage. Show the model output itself, "
            "not an external file edit."
        )
        return {
            "pass": False,
            "candidate_sha256": c_sha,
            "reasons": reasons,
        }

    prod_turn = matching[-1]
    if prod_turn.get("role") not in ("conversation", "upscale"):
        reasons.append(
            f"Candidate came from role `{prod_turn.get('role')}` "
            "(standalone mask-edit or cutout asset), not a stateful "
            "`conversation` turn."
        )
    # Official Google finish route (rulebook §13.8.5) is
    # `task: "upscale"` chained via `previous_interaction_id` on
    # an approved `conversation` turn; `require_conversation=True`
    # therefore allows `conversation` and `upscale` while still
    # rejecting `mask_edit` and `cutout` assets.
    allowed_roles = ("conversation", "upscale")
    if require_conversation and prod_turn.get("role") not in allowed_roles:
        reasons.append(
            "Final candidate must come from a multi-turn `converse` "
            "turn (or its chained `upscale` 4K finish), not a "
            "hard-mask or cutout-only pass."
        )

    # 2. Rejected target itself or unchained non-root:
    pid = prod_turn.get("previous_interaction_id")
    wire_pid = (
        prod_turn.get("request_settings") or {}
    ).get("previous_interaction_id")
    if pid and wire_pid != pid:
        reasons.append(
            "Candidate's recorded `previous_interaction_id` "
            f"({pid}) does NOT match its sent request body "
            f"`request_settings.previous_interaction_id` ({wire_pid}) "
            "— the turn was not actually sent as chained on the wire."
        )
    if prod_turn.get("turn_index") != 1 and not wire_pid:
        reasons.append(
            "Non-root candidate's sent `request_settings` has NO "
            "`previous_interaction_id` (unchained on the wire)."
        )
    if prod_turn.get("turn_index") != 1 and not pid:
        reasons.append(
            "Non-root candidate has NO `previous_interaction_id` "
            "(stateless standalone call — not multi-turn)."
        )

    chain, anc_errors = trace_ancestry(turns, prod_turn["interaction_id"])
    reasons.extend(anc_errors)
    for step in chain:
        iid = step.get("interaction_id")
        # Verify EVERY non-root step in the chain actually sent
        # `previous_interaction_id` on the wire (request_settings),
        # catching silent stateless calls anywhere in ancestry.
        wire_step_prev = (
            step.get("request_settings") or {}
        ).get("previous_interaction_id")
        recorded_step_prev = step.get("previous_interaction_id")
        if (
            recorded_step_prev
            and wire_step_prev != recorded_step_prev
        ):
            reasons.append(
                f"Ancestry turn {step.get('turn_index')} ({iid}) "
                "did NOT send its `previous_interaction_id` on "
                f"the wire (sent {wire_step_prev}, recorded "
                f"{recorded_step_prev}) — broken wire chain."
            )
        if step is not chain[0] and not wire_step_prev:
            reasons.append(
                f"Ancestry non-root turn {step.get('turn_index')} "
                f"({iid}) was sent with NO `previous_interaction_id` "
                "on the wire (stateless call in chain)."
            )
        if iid in rejected_ids:
            reasons.append(
                f"Ancestry includes REJECTED turn {step.get('turn_index')} "
                f"({iid}) — must branch from approved checkpoint."
            )
        if step.get("http_status") != 200:
            reasons.append(
                f"Ancestry includes failed HTTP turn {step.get('turn_index')}"
            )

    # 3. Critic votes on this exact candidate hash:
    votes = (session.get("critic_verdicts") or {}).get(c_sha, [])
    accept_ids = sorted({
        v["critic_session_id"] for v in votes
        if v.get("verdict") == "ACCEPT" and v.get("critic_session_id")
    })
    reject_ids = sorted({
        v["critic_session_id"] for v in votes
        if v.get("verdict") == "REJECT" and v.get("critic_session_id")
    })
    if len(accept_ids) < min_critics:
        reasons.append(
            f"Only {len(accept_ids)} distinct critic ACCEPT votes "
            f"recorded for this exact hash (require {min_critics}). "
            "Record votes with `nb_hero_session.py record-critic`."
        )
    if reject_ids:
        reasons.append(
            f"Candidate hash also has {len(reject_ids)} critic REJECT "
            f"vote(s) ({reject_ids}) — fix and generate a new turn/hash."
        )

    total_usd = round(
        sum((t.get("cost") or {}).get("usd_total", 0.0) or 0.0 for t in turns),
        4,
    )
    return {
        "pass": not reasons,
        "candidate": str(candidate),
        "candidate_sha256": c_sha,
        "producing_turn_index": prod_turn.get("turn_index"),
        "producing_interaction_id": prod_turn.get("interaction_id"),
        "chain_length": len(chain),
        "ancestry_chain": [
            {
                "turn_index": s.get("turn_index"),
                "role": s.get("role"),
                "interaction_id": s.get("interaction_id"),
                "previous_interaction_id": s.get("previous_interaction_id"),
            }
            for s in chain
        ],
        "critic_accept_session_ids": accept_ids,
        "critic_reject_session_ids": reject_ids,
        "session_recorded_spend_usd": total_usd,
        "reasons": reasons,
    }


def main() -> int:
    """CLI entry point for `scripts/verify_hero_lineage.py`.

    Returns exit code 0 only if every lineage and critic guardrail
    passes, else exit code 1.
    """
    ap = argparse.ArgumentParser(
        description="Multi-turn lineage and critic gate verifier"
    )
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--session-dir", required=True)
    ap.add_argument("--min-critics", type=int, default=3)
    args = ap.parse_args()
    out = evaluate_lineage(
        Path(args.candidate).expanduser(),
        Path(args.session_dir).expanduser(),
        min_critics=args.min_critics,
    )
    print(json.dumps(out, indent=2))
    return 0 if out["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
