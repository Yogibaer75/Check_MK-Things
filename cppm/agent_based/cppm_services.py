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

SECTION = Mapping[str, dict]


def parse_cppm_service(string_table: StringTable) -> SECTION:
    parsed = {}
    for line in string_table:
        if len(line) >= 3:
            parsed[line[0]] = {
                "exit_code": line[1],
                "output": line[2],
            }
    return parsed


snmp_section_cppm_service = SimpleSNMPSection(
    name="cppm_service",
    parse_function=parse_cppm_service,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.2021.8.1",
        oids=[
            "2",  # Service short name
            "100",  # exit code
            "101",  # output
        ],
    ),
    detect=startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.6.1"),
)


def discover_cppm_service(section: SECTION) -> DiscoveryResult:
    for service_name in section:
        yield Service(item=service_name)


def check_cppm_service(item: str, section: SECTION) -> CheckResult:
    data = section.get(item)
    if not data:
        return

    state = data.get("exit_code")
    output = data.get("output")
    result_state = 0  # OK

    if state != "0":
        result_state = 2  # CRITICAL

    yield Result(state=State(result_state), summary=output)


check_plugin_cppm_service = CheckPlugin(
    name="cppm_service",
    service_name="Service %s",
    discovery_function=discover_cppm_service,
    check_function=check_cppm_service,
)
