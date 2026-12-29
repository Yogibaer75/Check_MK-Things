#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

import operator

from cmk.agent_based.v2 import (  # type: ignore[import]
    SimpleSNMPSection,
    SNMPTree,
    StringTable,
    startswith,
)

# .1.3.6.1.4.1.2021.4.3.0 = INTEGER: 9289720    memTotalSwap
# .1.3.6.1.4.1.2021.4.4.0 = INTEGER: 7091488    memAvailSwap
# .1.3.6.1.4.1.2021.4.5.0 = INTEGER: 16205756   memTotalReal
# .1.3.6.1.4.1.2021.4.6.0 = INTEGER: 322264     memAvailReal
# .1.3.6.1.4.1.2021.4.14.0 = INTEGER: 438384    memBuffer
# .1.3.6.1.4.1.2021.4.15.0 = INTEGER: 5740020   memCached


def _info_str_to_bytes(info_str):
    return int(info_str.replace("kB", "").strip()) * 1024


def parse_cppm_mem(string_table: StringTable) -> dict:
    info = string_table
    # mandatory memory values
    try:
        parsed = {
            "MemTotal": _info_str_to_bytes(info[0][0]),
            "MemAvail": _info_str_to_bytes(info[0][1]),
        }
    except (IndexError, ValueError):
        return {}
    # optional memory values
    try:
        (
            parsed.update(
                {
                    "SwapTotal": _info_str_to_bytes(info[0][2]),
                    "SwapFree": _info_str_to_bytes(info[0][3]),
                    "Buffer": _info_str_to_bytes(info[0][4]),
                    "Cached": _info_str_to_bytes(info[0][5]),
                }
            ),
        )
    except ValueError:
        pass

    parsed["MemUsed"] = parsed["MemTotal"] - parsed["MemAvail"]
    for key in ["Buffer", "Cached"]:
        try:
            parsed["MemUsed"] -= parsed[key]  # Buffer and cache count as as free memory
        except KeyError:
            pass

    for target_key, (source_key_1, source_key_2), oper in zip(
        ["SwapUsed", "TotalTotal", "TotalUsed"],
        [("SwapTotal", "SwapFree"), ("MemTotal", "SwapTotal"), ("MemUsed", "SwapUsed")],
        [operator.sub, operator.add, operator.sub],
    ):
        try:
            parsed[target_key] = oper(parsed[source_key_1], parsed[source_key_2])
        except KeyError:
            pass

    parsed["error"] = False

    return parsed


snmp_section_cppm_mem = SimpleSNMPSection(
    name="ucd_cppm_mem",
    parse_function=parse_cppm_mem,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.2021.4",
        oids=[
            "5",  # memTotalReal
            "6",  # memAvailReal
            "3",  # memTotalSwap
            "4",  # memAvailSwap
            "14",  # memBuffer
            "15",  # memCached
        ],
    ),
    detect=startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.6.1"),
    parsed_section_name="ucd_mem",
)
