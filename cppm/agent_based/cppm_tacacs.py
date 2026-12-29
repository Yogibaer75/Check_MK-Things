#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from collections.abc import Mapping

from cmk.agent_based.v2 import (  # type: ignore[import]
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    Service,
    SimpleSNMPSection,
    SNMPTree,
    StringTable,
    check_levels,
    startswith,
)

SECTION = Mapping[str, str]


def parse_cppm_tacacs(string_table: StringTable) -> SECTION:
    parsed = {}
    for line in string_table:
        if len(line) >= 7:
            parsed = {
                "success": line[0],
                "failure": line[1],
                "count": line[2],
                "time": line[3],
                "auth_time": line[4],
                "service_policy_eval_time": line[5],
                "policy_eval_time": line[6],
            }
    return parsed


snmp_section_cppm_tacacs = SimpleSNMPSection(
    name="cppm_tacacs",
    parse_function=parse_cppm_tacacs,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.14823.1.6.1.1.2.7.1",
        oids=[
            "1",  # tacAuthCounterSuccess
            "2",  # tacAuthCounterFailure
            "3",  # tacAuthCounterCount
            "4",  # tacAuthCounterTime
            "5",  # tacAuthCounterAuthTime
            "6",  # tacServicePolicyEvalTime
            "7",  # tacPolicyEvalTime
        ],
    ),
    detect=startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.6.1"),
)


def discover_cppm_tacacs(section: SECTION) -> DiscoveryResult:
    if section:
        yield Service()


def check_cppm_tacacs(params: dict, section: SECTION) -> CheckResult:
    if not section:
        return

    item_to_label = {
        "success": "Successful authentications",
        "failure": "Failed authentications",
        "count": "Total authentications",
        "time": "Total authentication time",
        "auth_time": "Authentication time",
        "service_policy_eval_time": "Service policy evaluation time",
        "policy_eval_time": "Policy evaluation time",
    }
    item_to_render = {
        "success": "",
        "failure": "",
        "count": "",
        "time": " ms",
        "auth_time": " ms",
        "service_policy_eval_time": " ms",
        "policy_eval_time": " ms",
    }

    for item in section:
        yield from check_levels(
            value=int(section.get(item) or 0),
            levels_upper=params.get(item),
            metric_name=f"cppm_{item}",
            label=item_to_label.get(item, item),
            render_func=lambda x: f"{x}{item_to_render.get(item, '/s')}",
        )


check_plugin_cppm_tacacs = CheckPlugin(
    name="cppm_tacacs",
    service_name="TACACS statistics",
    discovery_function=discover_cppm_tacacs,
    check_function=check_cppm_tacacs,
    check_default_parameters={},
    check_ruleset_name="cppm_tacacs",
)
