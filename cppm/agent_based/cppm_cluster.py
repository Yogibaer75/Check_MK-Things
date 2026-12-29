#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from collections.abc import Mapping

from cmk.agent_based.v2 import (  # type: ignore[import]
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    Result,
    Service,
    SimpleSNMPSection,
    SNMPTree,
    State,
    StringTable,
    startswith,
)

SECTION = Mapping[str, str]


def parse_cppm_cluster(string_table: StringTable) -> SECTION:
    parsed = {}
    for line in string_table:
        if len(line) >= 2:
            parsed = {
                "node_type": line[0],
                "num_nodes": line[1],
            }
    return parsed


snmp_section_cppm_cluster = SimpleSNMPSection(
    name="cppm_cluster",
    parse_function=parse_cppm_cluster,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.14823.1.6.1.1.1.1.1",
        oids=[
            "5",  # Node type
            "7",  # Number of nodes
        ],
    ),
    detect=startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.6.1"),
)


def discover_cppm_cluster(section: SECTION) -> DiscoveryResult:
    if section:
        yield Service(parameters={"node": section.get("node_type", "Unknown")})


def check_cppm_cluster(params: dict, section: SECTION) -> CheckResult:
    if not section:
        return

    expected_type = params.get("node")
    configured_type = params.get("wanted_type")
    configured_count = params.get("num_of_nodes")
    node_type = section.get("node_type", "Unknown")
    num_nodes = int(section.get("num_nodes", 0))

    if configured_type and configured_type == "ignore":
        yield Result(
            state=State(0),
            summary=f"Node type is ignored, current node type: {node_type}",
        )
    elif configured_type and node_type != configured_type:
        yield Result(
            state=State(2),
            summary=f"Node type mismatch: expected {configured_type}, got {node_type}",
        )
    elif expected_type and section.get("node_type") != expected_type:
        yield Result(
            state=State(2),
            summary=f"Node type mismatch: expected {expected_type}, got {section.get('node_type')}",
        )
    else:
        yield Result(
            state=State(0),
            summary=f"Node type: {node_type}",
        )

    if configured_count and num_nodes != int(configured_count):
        yield Result(
            state=State(1),
            summary=f"Number of nodes mismatch: expected {configured_count}, got {num_nodes}",
        )
    else:
        yield Result(
            state=State(0),
            summary=f"Number of nodes: {num_nodes}",
        )


check_plugin_cppm_cluster = CheckPlugin(
    name="cppm_cluster",
    service_name="Cluster status",
    discovery_function=discover_cppm_cluster,
    check_function=check_cppm_cluster,
    check_default_parameters={},
    check_ruleset_name="cppm_cluster",
)
