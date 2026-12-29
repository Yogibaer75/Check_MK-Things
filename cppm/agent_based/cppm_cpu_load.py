#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from typing import List

from cmk.agent_based.v2 import (  # type: ignore[import]
    SNMPSection,
    SNMPTree,
    StringTable,
    startswith,
)
from cmk.plugins.lib.cpu import Load, Section  # type: ignore[import]


def parse_cppm_cpu_load(string_table: List[StringTable]) -> Section | None:
    cpu_loads, cpu_count = string_table
    if len(cpu_loads) != 3:
        return None
    return Section(
        load=Load(
            *(
                float(float_cpu_load_str.replace(",", "."))
                if float_cpu_load_str
                else float(int_cpu_load_str) / 100.0
                if int_cpu_load_str
                else 0
                for int_cpu_load_str, float_cpu_load_str in cpu_loads
            )
        ),
        num_cpus=len(cpu_count)
        if cpu_count
        else 1,  # fallback to 1 if we don't get the number of cpu's from SNMP
    )


snmp_section_cppm_cpu_load = SNMPSection(
    name="cppm_cpu_load",
    parsed_section_name="cpu",
    parse_function=parse_cppm_cpu_load,
    fetch=[
        SNMPTree(
            base=".1.3.6.1.4.1.2021.10.1",
            oids=[
                "5",  # UCD-SNMP-MIB::laLoadInt       Int table
                "6",  # UCD-SNMP-MIB::laLoadFloat     Float table
            ],
        ),
        SNMPTree(
            base=".1.3.6.1.2.1.25.3.3.1",
            oids=[
                "1",  # HOST-RESOURCES-V2-MIB::hrProcessorFrwID
            ],
        ),
    ],
    detect=startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.6.1"),
)
