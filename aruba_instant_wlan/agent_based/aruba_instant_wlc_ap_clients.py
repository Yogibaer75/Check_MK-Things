#!/usr/bin/env python3
"""Aruba Instant WLAN associated clients per access point."""
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from collections import Counter

from cmk.agent_based.v2 import (  # type: ignore
    SimpleSNMPSection,
    SNMPTree,
    StringTable,
)
from cmk_addons.plugins.aruba_instant_wlan.lib import DETECT_ARUBA_INSTANT_WLC  # type: ignore


def parse_aruba_instant_wlc_ap_clients(
    string_table: StringTable,
) -> dict[str, int]:
    """Count client associations by AP hostname."""
    return dict(Counter(ap_name for (ap_name,) in string_table if ap_name))


snmp_section_aruba_instant_wlc_ap_clients = SimpleSNMPSection(
    name="aruba_instant_wlc_ap_clients",
    detect=DETECT_ARUBA_INSTANT_WLC,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.14823.2.3.3.1.2.5.1",
        oids=["4"],  # Associated AP hostname
    ),
    parse_function=parse_aruba_instant_wlc_ap_clients,
)
