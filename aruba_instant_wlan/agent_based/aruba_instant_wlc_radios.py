#!/usr/bin/env python3
"""Aruba Instant WLAN radio checks."""
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from collections.abc import Sequence

from cmk.agent_based.v2 import (  # type: ignore
    SNMPSection,
    SNMPTree,
    StringTable,
)
from cmk_addons.plugins.aruba_instant_wlan.lib import DETECT_ARUBA_INSTANT_WLC  # type: ignore


def normalize_mac(value: str) -> str:
    return value.strip().replace(" ", "").replace(":", "").upper()


def parse_aruba_instant_wlc_radios(
    string_table: Sequence[StringTable],
) -> dict[str, dict[str, dict[str, str | int]]] | None:
    ap_table, radio_table = string_table

    ap_names: dict[str, str] = {}

    for mac, name in ap_table:
        if mac and name:
            ap_names[normalize_mac(mac)] = name

    radios: dict[str, dict[str, dict[str, str | int]]] = {}

    for (
        mac,
        radio_id,
        channel,
        power,
        noise,
        utilization,
        status,
        mode,
    ) in radio_table:
        ap_name = ap_names.get(normalize_mac(mac))

        if not ap_name:
            continue

        if ap_name not in radios:
            radios[ap_name] = {}

        radios[ap_name][radio_id] = {
            "channel": channel,
            "power": int(power),
            "noise": -abs(int(noise)),
            "utilization": int(utilization),
            "status": int(status),
            "mode": mode,
        }

    return radios


snmp_section_aruba_instant_wlc_radios = SNMPSection(
    name="aruba_instant_wlc_radios",
    detect=DETECT_ARUBA_INSTANT_WLC,
    fetch=[
        SNMPTree(
            base=".1.3.6.1.4.1.14823.2.3.3.1.2.1.1",
            oids=["1", "2"],
        ),
        SNMPTree(
            base=".1.3.6.1.4.1.14823.2.3.3.1.2.2.1",
            oids=["1", "2", "4", "5", "6", "7", "20", "22"],
        ),
    ],
    parse_function=parse_aruba_instant_wlc_radios,
)
