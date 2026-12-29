#!/usr/bin/env python3
"""Aruba instant WLC connected clients"""
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from cmk.agent_based.v2 import (  # type: ignore
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    Result,
    Service,
    SimpleSNMPSection,
    SNMPTree,
    State,
    StringTable,
)
from cmk_addons.plugins.aruba_instant_wlan.lib import DETECT_ARUBA_INSTANT_WLC  # type: ignore


def parse_aruba_instant_wlc_connected_clients(
    string_table: StringTable,
) -> dict[str, str] | None:
    """parse wlc connected clients"""
    section: dict[str, str] = {}
    for client_mac, client_name in string_table:
        mac_string = ":".join(f"{ord(b):02x}" for b in client_mac)
        section.setdefault(mac_string, client_name)
    return section


snmp_section_aruba_instant_wlc_connected_clients = SimpleSNMPSection(
    name="aruba_instant_wlc_connected_clients",
    detect=DETECT_ARUBA_INSTANT_WLC,
    parse_function=parse_aruba_instant_wlc_connected_clients,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.14823.2.3.3.1.2.4.1",
        oids=[
            "1",  # Client MAC
            "5",  # Client Name
        ],
    ),
)


def discover_aruba_instant_wlc_connected_clients(
    section: dict[str, str],
) -> DiscoveryResult:
    """discover service if data present"""
    if section:
        yield Service()


def check_aruba_instant_wlc_connected_clients(section: dict[str, str]) -> CheckResult:
    """check the numbe of connected clients"""
    if not section:
        yield Result(state=State(0), summary="No clients connected")
    else:
        num_clients = 0
        extended_message: list[str] = []
        for key, data in section.items():
            num_clients += 1
            extended_message.append(f"Client: {data}, MAC: {key}")

        notice = "\n".join(extended_message)
        yield Result(state=State(0), summary=f"{num_clients} connected")
        yield Result(state=State(0), notice=notice)


check_plugin_aruba_instant_wlc_connected_clients = CheckPlugin(
    name="aruba_instant_wlc_connected_clients",
    service_name="Connected Clients",
    discovery_function=discover_aruba_instant_wlc_connected_clients,
    check_function=check_aruba_instant_wlc_connected_clients,
)
