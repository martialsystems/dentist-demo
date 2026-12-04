# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Publish-law transitions. Requires the GraphForge checkout on PYTHONPATH."""

from __future__ import annotations

import unittest

from graphforge import LawBlockedError, require_law

from dentforge.graphs.publish_law import build_graph


CLEAN = {
    "demo_labeled": True,
    "phi_transmitted": False,
    "form_posts": False,
    "third_party_scripts": False,
    "health_form_present": True,
    "portal_handoff": True,
    "forbidden_name": False,
}


class PublishLawTest(unittest.TestCase):
    def test_clean_state_is_allowed(self) -> None:
        result = require_law(
            build_graph(),
            CLEAN,
            allow_decisions={"allow"},
            law_id="publish_public_demo",
            thread_id="clean",
            audit=False,
        )
        self.assertTrue(result.ok)
        self.assertEqual(result.decision, "allow")

    def test_phi_post_is_blocked(self) -> None:
        state = dict(CLEAN, phi_transmitted=True, form_posts=True)
        with self.assertRaises(LawBlockedError):
            require_law(
                build_graph(),
                state,
                allow_decisions={"allow"},
                law_id="publish_public_demo",
                thread_id="phi",
                audit=False,
            )

    def test_history_without_portal_handoff_is_blocked(self) -> None:
        state = dict(CLEAN, portal_handoff=False)
        with self.assertRaises(LawBlockedError):
            require_law(
                build_graph(),
                state,
                allow_decisions={"allow"},
                law_id="publish_public_demo",
                thread_id="portal",
                audit=False,
            )


if __name__ == "__main__":
    unittest.main()
