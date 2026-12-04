# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Laws registered for graphforge-gate."""

from __future__ import annotations


def laws():
    from dentforge.graphs.publish_law import build_graph

    clean = {
        "demo_labeled": True,
        "phi_transmitted": False,
        "form_posts": False,
        "third_party_scripts": False,
        "health_form_present": True,
        "portal_handoff": True,
        "forbidden_name": False,
    }
    return [
        {
            "id": "publish_public_demo",
            "build": build_graph,
            "state": clean,
            "allow_decisions": ["allow"],
        }
    ]
