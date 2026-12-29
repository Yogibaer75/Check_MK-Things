#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from collections.abc import Mapping

from cmk.agent_based.v2 import (  # type: ignore[import]
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    OIDEnd,
    Service,
    SimpleSNMPSection,
    SNMPTree,
    StringTable,
    check_levels,
    startswith,
)

SECTION = Mapping[str, Mapping[str, str]]


def parse_cppm_radius(string_table: StringTable) -> SECTION:
    parsed = {}
    for line in string_table:
        if len(line) >= 6:
            parsed[line[1]] = {
                "success": line[2],
                "failure": line[3],
                "count": line[4],
                "time": line[5],
            }
    return parsed


snmp_section_cppm_radius = SimpleSNMPSection(
    name="cppm_radius",
    parse_function=parse_cppm_radius,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.14823.1.6.1.1.2.2.1",
        oids=[
            OIDEnd(),
            "2",  # SourceName
            "3",  # Successful authentications
            "4",  # Failed authentications
            "5",  # Counter of total authentications
            "6",  # Time taken for authentications
        ],
    ),
    detect=startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.6.1"),
)


def discover_cppm_radius(section: SECTION) -> DiscoveryResult:
    for item in section:
        yield Service(item=item)


def check_cppm_radius(item: str, params: dict, section: SECTION) -> CheckResult:
    data = section.get(item)
    if not data:
        return

    item_to_label = {
        "success": "Successful authentications",
        "failure": "Failed authentications",
        "count": "Total authentications",
        "time": "Total authentication time",
    }
    item_to_render = {
        "success": "",
        "failure": "",
        "count": "",
        "time": " ms",
    }

    for item in data:
        yield from check_levels(
            value=int(data.get(item) or 0),
            levels_upper=params.get(item),
            metric_name=f"cppm_{item}",
            label=item_to_label.get(item, item),
            render_func=lambda x: f"{x}{item_to_render.get(item, '/s')}",
        )


check_plugin_cppm_radius = CheckPlugin(
    name="cppm_radius",
    service_name="Radius statistics %s",
    discovery_function=discover_cppm_radius,
    check_function=check_cppm_radius,
    check_default_parameters={},
    check_ruleset_name="cppm_radius",
)
