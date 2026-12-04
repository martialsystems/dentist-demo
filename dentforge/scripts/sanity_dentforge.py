#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Scan the built site and fail closed unless publish law allows it."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT)]

ENGINE = Path(os.environ.get("GRAPHFORGE_ROOT", Path.home() / "graphforge"))
sys.path[:0] = [str(ENGINE / "src")]

from graphforge import LawBlockedError, require_law  # noqa: E402
from graphforge import __version__ as engine_version  # noqa: E402

from dentforge.graphs.publish_law import build_graph  # noqa: E402

# sha256 of lowercase words that must never appear (kept hashed so the names are not published)
BANNED_SHA256 = frozenset((
    "a31bec8185e2cfe0fdea11cf04651fe00d5bff323e3b37ac3cbccdb9c14f7f4a",
    "e96e35a376f8bb39cd7cb24e11f9efbfbe372aba9477a9e90bd094915c71fa9c",
    "20f9c9d99f2262ad8406f9a8961fcb042a066878fe1008e23de1ad584fbbf20f",
    "90cc33a41b541af2c1964e3e10a46088cbdedf63031efaa35d588a698c91193f",
))
THIRD_PARTY = (
    "googletagmanager",
    "google-analytics",
    "facebook.net",
    "maps.googleapis",
    "jquery",
    "connect.facebook",
)


def page_state(name: str, html: str) -> dict:
    low = html.lower()
    health = name == "health-history.html"
    return {
        "demo_labeled": "demo-bar" in low and "fictional" in low,
        "phi_transmitted": any(
            token in low
            for token in (
                "method=\"post\"",
                "method='post'",
                "fetch(",
                "xmlhttprequest",
                "sendbeacon",
                "localstorage",
                "mailto:",
            )
        ),
        # A form only counts if it can submit somewhere: a POST, or an action that is not javascript:void(0).
        "form_posts": bool(re.search(r"<form[^>]*(method=[\"']?post|action=[\"']?(?!javascript:)[^\"'\s>]+)", low)),
        "third_party_scripts": any(token in low for token in THIRD_PARTY),
        "health_form_present": health,
        "portal_handoff": (not health)
        or (
            "nothing you type is sent or saved" in low
            and "business associate" in low
            and "notice of privacy practices" in low
        ),
        "forbidden_name": any(hashlib.sha256(w.encode()).hexdigest() in BANNED_SHA256 for w in set(re.findall(r"[a-z]+", low))),
    }


def main() -> int:
    graph = build_graph()
    blocked = 0
    for path in sorted(ROOT.glob("*.html")):
        state = page_state(path.name, path.read_text(encoding="utf-8"))
        try:
            require_law(
                graph,
                state,
                allow_decisions={"allow"},
                law_id="publish_public_demo",
                thread_id=path.name,
                audit=False,
            )
        except LawBlockedError as exc:
            blocked += 1
            print(f"BLOCK {path.name}: {exc.result.violations}")
    bad = {
        "demo_labeled": False,
        "phi_transmitted": True,
        "form_posts": True,
        "third_party_scripts": False,
        "health_form_present": True,
        "portal_handoff": False,
        "forbidden_name": False,
    }
    raised = False
    try:
        require_law(
            graph,
            bad,
            allow_decisions={"allow"},
            law_id="publish_public_demo",
            thread_id="negative",
            audit=False,
        )
    except LawBlockedError:
        raised = True
    if not raised:
        print("negative case was allowed")
        return 1
    if blocked:
        return 1
    logs = ROOT / "logs"
    logs.mkdir(exist_ok=True)
    payload = {
        "graphforge_sha": "unpinned-local",
        "graphforge_version": engine_version,
        "all_pass": True,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "pages": len(list(ROOT.glob("*.html"))),
    }
    (logs / "dentforge_verification.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"ok publish law, engine {engine_version}, negative case blocked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
