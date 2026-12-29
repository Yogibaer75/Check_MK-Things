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
    get_value_store,
    startswith,
)
from cmk.plugins.lib.df import (  # type: ignore[import]
    FILESYSTEM_DEFAULT_PARAMS,
    df_check_filesystem_single,
)

SECTION = Mapping[str, str]


def parse_cppm_disk(string_table: StringTable) -> SECTION:
    parsed = {}
    for line in string_table:
        if len(line) >= 2:
            parsed = {
                "total_space": line[0],
                "free_space": line[1],
            }
    return parsed


snmp_section_cppm_disk = SimpleSNMPSection(
    name="cppm_disk",
    parse_function=parse_cppm_disk,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.14823.1.6.1.1.1.1.1",
        oids=[
            "14",  # Disk space total
            "15",  # Disk space free
        ],
    ),
    detect=startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.6.1"),
)


def discover_cppm_disk(section: SECTION) -> DiscoveryResult:
    if section:
        yield Service()


def check_cppm_disk(params, section: SECTION) -> CheckResult:
    if not section:
        return

    capacity = (
        float(section.get("total_space", "0.0").replace(",", ".")) / 1024.0 / 1024.0
    )
    avail_mb = (
        float(section.get("free_space", "0.0").replace(",", ".")) / 1024.0 / 1024.0
    )

    yield from df_check_filesystem_single(
        get_value_store(), "System", capacity, avail_mb, 0, None, None, params=params
    )


check_plugin_cppm_disk = CheckPlugin(
    name="cppm_disk",
    service_name="Disk space",
    discovery_function=discover_cppm_disk,
    check_function=check_cppm_disk,
    check_default_parameters=FILESYSTEM_DEFAULT_PARAMS,
    check_ruleset_name="filesystem",
)
