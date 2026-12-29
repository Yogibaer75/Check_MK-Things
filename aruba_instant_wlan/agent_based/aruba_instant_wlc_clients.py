#!/usr/bin/env python3
"""Aruba instant WLC clients on SSID"""
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from collections.abc import Sequence

from cmk.agent_based.v2 import (  # type: ignore
    SNMPSection,
    SNMPTree,
    StringTable,
)
from cmk.plugins.lib.wlc_clients import ClientsTotal, WlcClientsSection  # type: ignore
from cmk_addons.plugins.aruba_instant_wlan.lib import DETECT_ARUBA_INSTANT_WLC  # type: ignore


def parse_aruba_instant_wlc_clients(
    string_table: Sequence[StringTable],
) -> WlcClientsSection[ClientsTotal]:
    """parse wlc client data"""
    section: WlcClientsSection[ClientsTotal] = WlcClientsSection()

    for ssid_name, ssid_state, num_clients_str in string_table[0]:
        if ssid_name == "":
            continue
        if int(ssid_state) == 1:
            continue
        num_clients = int(num_clients_str)
        section.total_clients += num_clients
        section.clients_per_ssid[ssid_name] = ClientsTotal(total=num_clients)
    return section


snmp_section_aruba_instant_wlc_clients: SNMPSection[
    StringTable, WlcClientsSection[ClientsTotal]
] = SNMPSection(
    name="aruba_instant_wlc_clients",
    detect=DETECT_ARUBA_INSTANT_WLC,
    parse_function=parse_aruba_instant_wlc_clients,
    parsed_section_name="wlc_clients",
    fetch=[
        SNMPTree(
            base=".1.3.6.1.4.1.14823.2.3.3.1.1.7.1",
            oids=[
                "2",  # SSIDName
                "3",  # SSIDState
                "4",  # connected Clients
            ],
        ),
    ],
)
