#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/serve_local.py
==============================================================================

PURPOSE:
Local development HTTP server for heathandcity.com that serves static files
and proxies POST /api/demo/triage to OpenRouter using the latest GPT-Luna
model, mirroring ~/kay-worker/src/public_demo.js (two-stage dictionary
pre-filter and white-labelled triage response).

WHAT THIS FILE IS NOT FOR:
- Never deployed to production (GitHub Pages + Cloudflare Worker handle prod).
- Never logs, prints, or returns the OPENROUTER_API_KEY value, upstream model
  identifiers, provider names, or email bodies.

INVARIANTS:
1. Binds strictly to loopback (127.0.0.1:8080).
2. Matches the request and white-labelled response JSON schema of
   ~/kay-worker/src/public_demo.js.
==============================================================================
"""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import sys
import time
from typing import Any, Dict, List, Set, Tuple
import urllib.error
import urllib.request

# Loopback host and port for local preview.
HOST = "127.0.0.1"
PORT = 8080

# Maximum accepted JSON body size in bytes (512 KiB for 250+ terms).
MAX_BODY_BYTES = 524288

# Rolling alias and explicit fallback matching kay-worker/src/public_demo.js.
PUBLIC_DEMO_MODEL = "~openai/gpt-luna-latest"
PUBLIC_DEMO_FALLBACK_MODEL = "openai/gpt-6-luna"
OPENROUTER_CHAT_URL = "https://openrouter.ai/api/v1/chat/completions"

# Public white-labelled engine label returned to the browser UI.
PUBLIC_ENGINE_NAME = "Heath & City"

# Eight universal routing queues for UK professional practices.
PUBLIC_DEMO_BUCKETS: Dict[str, str] = {
    "urgent_action": "Urgent Action / Deadline",
    "client_matter": "Client Matter / Casework",
    "billing_accounts": "Billing, Fees & Accounts",
    "compliance_risk": "Compliance, Privacy & Risk",
    "diary_scheduling": "Diary & Scheduling",
    "document_prep": "Document Review & Drafting",
    "third_party": "Insurers, Suppliers & Third Parties",
    "routine_fyi": "Routine / For Information",
}

PRIORITY_LABELS: Dict[str, str] = {
    "P0": "Urgent — Immediate",
    "P1": "Today",
    "P2": "Routine",
}

REPO_ROOT = Path(__file__).resolve().parent.parent


def clamp_confidence(value: Any) -> float:
    """Clamp a raw numeric confidence value into [0.0, 1.0]."""
    try:
        num = float(value)
    except (TypeError, ValueError):
        return 0.0
    if num != num:
        return 0.0
    return round(max(0.0, min(1.0, num)), 4)


def term_candidates(term: str) -> List[str]:
    """Extract lowercase phrase, acronym, and slash candidates from a term."""
    raw = str(term or "")
    out: Set[str] = set()
    base = raw.split("(")[0].strip().lower()
    if len(base) >= 2:
        out.add(base)

    for match in re.findall(r"\(([^)]+)\)", raw):
        inner = match.strip().lower()
        if len(inner) >= 2:
            out.add(inner)
        for part in inner.split("/"):
            clean = part.strip()
            if len(clean) >= 2:
                out.add(clean)

    for part in raw.split("/"):
        clean = re.sub(r"[()]", "", part).strip().lower()
        if len(clean) >= 2:
            out.add(clean)
    return list(out)


def _matches_text(candidates: List[str], text_lower: str) -> bool:
    """Return True if any candidate matches text with word-boundary safety."""
    for cand in candidates:
        if len(cand) <= 4:
            if re.search(rf"\b{re.escape(cand)}\b", text_lower):
                return True
        elif cand in text_lower:
            return True
    return False


def filter_relevant_glossary(
    email: Dict[str, Any], glossary: List[Any]
) -> Tuple[List[Dict[str, Any]], int, int]:
    """Fast deterministic pre-filter mirroring public_demo.js."""
    valid = [
        item for item in glossary
        if isinstance(item, dict) and item.get("term") and item.get("definition")
    ]
    total = len(valid)
    text_lower = (
        f"{str(email.get('subject') or '')} {str(email.get('body') or '')}"
    ).lower()

    matched: List[Dict[str, Any]] = []
    custom: List[Dict[str, Any]] = []
    seen: Set[str] = set()
    cat_hits: Dict[str, int] = {}

    for item in valid:
        term_key = str(item["term"]).strip().lower()
        cat = str(item.get("category") or "Practice").strip()
        if cat == "Custom" and len(custom) < 15:
            custom.append(item)
            seen.add(term_key)

        if _matches_text(term_candidates(item["term"]), text_lower):
            cat_hits[cat] = cat_hits.get(cat, 0) + 1
            if term_key not in seen and len(matched) < 35:
                matched.append(item)
                seen.add(term_key)

    custom_hits = sum(
        1 for c in custom
        if _matches_text(term_candidates(c["term"]), text_lower)
    )
    matched_count = len(matched) + custom_hits

    selected = matched + custom
    if len(selected) < 12 and valid:
        dominant = max(cat_hits, key=cat_hits.get) if cat_hits else ""
        added = 0
        for item in valid:
            if added >= 10:
                break
            term_key = str(item["term"]).strip().lower()
            if term_key in seen:
                continue
            if not dominant or str(item.get("category") or "") == dominant:
                selected.append(item)
                seen.add(term_key)
                added += 1

    return selected, matched_count, total


def build_triage_prompt(
    email: Dict[str, Any], selected_glossary: List[Dict[str, Any]]
) -> str:
    """Format the structured prompt using only pre-filtered terms."""
    queue_lines = "\n".join(
        f"- {k}: {v}" for k, v in PUBLIC_DEMO_BUCKETS.items()
    )
    dict_lines = [
        f"- {str(item['term']).strip()} "
        f"({str(item.get('category') or 'Practice').strip()}): "
        f"{str(item['definition']).strip()}"
        for item in selected_glossary
    ]
    dict_text = "\n".join(dict_lines) or "(none supplied)"

    return (
        "Analyse the incoming email below for a UK boutique professional\n"
        "practice (barristers, family offices, medical consultants, estate\n"
        "agents, insurance brokers, stockbrokers, accountants, IT support,\n"
        "creative talent, or art galleries).\n\n"
        "Choose exactly one recommended_bucket from these keys:\n"
        f"{queue_lines}\n\n"
        "Pre-filtered active practice dictionary (recognise matching terms):\n"
        f"{dict_text}\n\n"
        "Return strictly valid JSON only (no markdown fences) with keys:\n"
        '- "recommended_bucket": one of the 8 keys above\n'
        '- "recommended_bucket_name": matching display label\n'
        '- "priority": "P0" (immediate), "P1" (today), or "P2" (routine)\n'
        '- "priority_label": "Urgent — Immediate", "Today", or "Routine"\n'
        '- "confidence": number between 0.0 and 1.0\n'
        '- "rationale": 1 to 2 concise sentences explaining the routing\n'
        '- "category_scores": top 5 array of { "bucket", "name", '
        '"confidence" } sorted descending by confidence (0.0 to 1.0)\n'
        '- "executive_summary": 2 to 3 clear sentences in British English\n'
        '- "extracted_details": object with keys "practice_area",\n'
        '  "client_or_party", "reference", "monetary_value", "key_deadline"\n'
        '  (use "Not stated" when absent)\n'
        '- "risk_and_compliance_flags": array of concise warning strings\n'
        '- "recognised_terms": array of { "term", "category", "definition",\n'
        '  "context" } for matched dictionary terms (keep context concise)\n'
        '- "recommended_actions": array of 2 to 5 concrete next actions\n'
        '- "suggested_reply": short, polite British English draft reply\n'
        "  clearly ready for human review before sending\n\n"
        "Email metadata and body:\n"
        f"From: {str(email.get('sender') or '')[:300]}\n"
        f"To: {str(email.get('recipient') or '')[:300]}\n"
        f"Subject: {str(email.get('subject') or '')[:400]}\n"
        "Body:\n"
        f"{str(email.get('body') or '')[:12000]}"
    )


def normalise_triage(raw: Dict[str, Any]) -> Dict[str, Any]:
    """Validate and normalise model JSON into the stable API shape."""
    bucket = raw.get("recommended_bucket")
    if bucket not in PUBLIC_DEMO_BUCKETS:
        bucket = "client_matter"

    priority = raw.get("priority")
    if priority not in PRIORITY_LABELS:
        priority = "P1"

    details = raw.get("extracted_details")
    if not isinstance(details, dict):
        details = {}

    raw_scores = raw.get("category_scores")
    scores: List[Dict[str, Any]] = []
    if isinstance(raw_scores, list):
        for item in raw_scores[:5]:
            if not isinstance(item, dict):
                continue
            key = item.get("bucket")
            if key not in PUBLIC_DEMO_BUCKETS:
                key = bucket
            scores.append({
                "bucket": key,
                "name": str(item.get("name") or PUBLIC_DEMO_BUCKETS[key]),
                "confidence": clamp_confidence(item.get("confidence")),
            })
        scores.sort(key=lambda s: s["confidence"], reverse=True)
    if not scores:
        scores = [{
            "bucket": bucket,
            "name": PUBLIC_DEMO_BUCKETS[bucket],
            "confidence": clamp_confidence(raw.get("confidence")),
        }]

    raw_terms = raw.get("recognised_terms")
    terms: List[Dict[str, str]] = []
    if isinstance(raw_terms, list):
        for item in raw_terms[:20]:
            if isinstance(item, dict) and item.get("term"):
                terms.append({
                    "term": str(item["term"]),
                    "category": str(item.get("category") or "Practice"),
                    "definition": str(item.get("definition") or ""),
                    "context": str(item.get("context") or ""),
                })

    flags = raw.get("risk_and_compliance_flags")
    actions = raw.get("recommended_actions")

    return {
        "recommended_bucket": bucket,
        "recommended_bucket_name": PUBLIC_DEMO_BUCKETS[bucket],
        "priority": priority,
        "priority_label": PRIORITY_LABELS[priority],
        "confidence": clamp_confidence(raw.get("confidence")),
        "rationale": str(raw.get("rationale") or "").strip(),
        "category_scores": scores,
        "executive_summary": str(raw.get("executive_summary") or "").strip(),
        "extracted_details": {
            "practice_area": str(details.get("practice_area") or "Not stated"),
            "client_or_party": str(
                details.get("client_or_party") or "Not stated"
            ),
            "reference": str(details.get("reference") or "Not stated"),
            "monetary_value": str(
                details.get("monetary_value") or "Not stated"
            ),
            "key_deadline": str(details.get("key_deadline") or "Not stated"),
        },
        "risk_and_compliance_flags": (
            [str(x) for x in flags[:8]] if isinstance(flags, list) else []
        ),
        "recognised_terms": terms,
        "recommended_actions": (
            [str(x) for x in actions[:8]] if isinstance(actions, list) else []
        ),
        "suggested_reply": str(raw.get("suggested_reply") or "").strip(),
    }


def call_openrouter(
    model: str, prompt: str, api_key: str
) -> Tuple[int, Dict[str, Any] | None]:
    """Post one chat-completion request to OpenRouter and return status/JSON."""
    body = json.dumps({
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a discreet, precise operations triage assistant "
                    "for UK professional practices. Write strictly in British "
                    "Professional English and return valid JSON only."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.1,
        "max_tokens": 2600,
    }).encode("utf-8")

    req = urllib.request.Request(
        OPENROUTER_CHAT_URL,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "HTTP-Referer": "https://heathandcity.com/demo/",
            "X-Title": PUBLIC_ENGINE_NAME,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, None


class LocalDemoHandler(SimpleHTTPRequestHandler):
    """Static file server with a single POST /api/demo/triage proxy route."""

    def _send_json(self, payload: Dict[str, Any], status: int) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self) -> None:
        """Handle POST /api/demo/triage with white-labelled output."""
        if self.path != "/api/demo/triage":
            self._send_json({"ok": False, "error": "Not found."}, 404)
            return

        api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
        if not api_key:
            self._send_json(
                {
                    "ok": False,
                    "error": "Private triage server credential not configured.",
                },
                503,
            )
            return

        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0 or length > MAX_BODY_BYTES:
            self._send_json(
                {"ok": False, "error": "Invalid or oversized payload."}, 413
            )
            return

        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(
                {"ok": False, "error": "Invalid JSON payload."}, 400
            )
            return

        email = payload.get("email") if isinstance(payload, dict) else None
        if not isinstance(email, dict):
            self._send_json(
                {"ok": False, "error": "Missing 'email' object."}, 400
            )
            return

        glossary = payload.get("glossary")
        if not isinstance(glossary, list):
            glossary = []

        started = time.monotonic()
        selected, matched_count, total = filter_relevant_glossary(
            email, glossary
        )
        prompt = build_triage_prompt(email, selected)

        try:
            model_used = PUBLIC_DEMO_MODEL
            status, result = call_openrouter(model_used, prompt, api_key)
            if status == 400:
                model_used = PUBLIC_DEMO_FALLBACK_MODEL
                status, result = call_openrouter(model_used, prompt, api_key)

            if not result:
                self._send_json(
                    {
                        "ok": False,
                        "error": f"Private triage server error (HTTP {status}).",
                    },
                    502,
                )
                return

            choices = result.get("choices") or []
            content = (
                str(choices[0]["message"]["content"])
                if choices and isinstance(choices[0], dict)
                else ""
            )
            cleaned = re.sub(
                r"^```json\s*|\s*```$", "", content.strip(), flags=re.I
            )
            parsed = json.loads(cleaned)
            elapsed_ms = int((time.monotonic() - started) * 1000)
            self._send_json(
                {
                    "ok": True,
                    "engine": PUBLIC_ENGINE_NAME,
                    "latency_ms": elapsed_ms,
                    "glossary_total": total,
                    "glossary_matched": matched_count,
                    "triage": normalise_triage(parsed),
                },
                200,
            )
        except Exception:
            self._send_json(
                {"ok": False, "error": "Private triage server error."}, 502
            )


def main() -> int:
    """Start the local preview server on 127.0.0.1:8080."""
    handler = partial(LocalDemoHandler, directory=str(REPO_ROOT))
    server = ThreadingHTTPServer((HOST, PORT), handler)
    print(f"Serving Heath & City local preview on http://{HOST}:{PORT}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
