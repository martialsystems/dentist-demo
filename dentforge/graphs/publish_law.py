# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Fail closed unless a public page is allowed to ship."""

from __future__ import annotations

from typing import Any

from graphforge import END, START, StateGraph, last_value, operator_add
from graphforge.state import ChannelSpec, StateSchema


def build_graph() -> StateGraph:
    schema = StateSchema.from_specs(
        [
            ChannelSpec("demo_labeled", last_value, default=False),
            ChannelSpec("phi_transmitted", last_value, default=True),
            ChannelSpec("form_posts", last_value, default=True),
            ChannelSpec("third_party_scripts", last_value, default=True),
            ChannelSpec("health_form_present", last_value, default=False),
            ChannelSpec("portal_handoff", last_value, default=False),
            ChannelSpec("forbidden_name", last_value, default=True),
            ChannelSpec("decision", last_value, default=None),
            ChannelSpec("violations", operator_add, default=[]),
            ChannelSpec("events", operator_add, default=[]),
        ]
    )
    graph = StateGraph(schema, name="dentforge.publish")

    def inspect(state: dict[str, Any]) -> dict[str, Any]:
        violations: list[str] = []
        if not state.get("demo_labeled"):
            violations.append("missing fictional demo label")
        if state.get("phi_transmitted"):
            violations.append("phi would leave the browser")
        if state.get("form_posts"):
            violations.append("a form can post")
        if state.get("third_party_scripts"):
            violations.append("third-party script on the page")
        if state.get("forbidden_name"):
            violations.append("real practice or person name in the page")
        if state.get("health_form_present") and not state.get("portal_handoff"):
            violations.append("health history is not a portal handoff")
        return {"violations": violations, "events": [{"node": "inspect", "n": len(violations)}]}

    def allow(state: dict[str, Any]) -> dict[str, Any]:
        return {"decision": "allow", "events": [{"node": "allow"}]}

    def block(state: dict[str, Any]) -> dict[str, Any]:
        return {"decision": "block_publish", "events": [{"node": "block"}]}

    def route(state: dict[str, Any]) -> str:
        return "block" if state.get("violations") else "allow"

    graph.add_node("inspect", inspect)
    graph.add_node("allow", allow)
    graph.add_node("block", block)
    graph.add_edge(START, "inspect")
    graph.add_conditional_edges("inspect", route, {"allow": "allow", "block": "block"})
    graph.add_edge("allow", END)
    graph.add_edge("block", END)
    return graph
