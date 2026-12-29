#!/usr/bin/env python3
"""Aruba instant WLC AP check"""
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from typing import NamedTuple, TypedDict

from cmk.agent_based.v2 import (  # type: ignore
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    FixedLevelsT,
    NoLevelsT,
    Result,
    Service,
    SimpleSNMPSection,
    SNMPTree,
    State,
    StringTable,
    check_levels,
)
from cmk.plugins.lib import uptime  # type: ignore
from cmk_addons.plugins.aruba_instant_wlan.lib import DETECT_ARUBA_INSTANT_WLC  # type: ignore


class APStats(TypedDict):
    """AP stats levels definition"""

    util: FixedLevelsT[float] | NoLevelsT
    mem_used: FixedLevelsT[float] | NoLevelsT
    ap_clients: FixedLevelsT[float] | NoLevelsT
    radios: dict[str, dict[str, FixedLevelsT[float] | NoLevelsT]]


class WLCAp(NamedTuple):
    """named tuple definition"""

    status: str
    ip_addr: str
    model: str
    serial: str
    role: str
    uptime: int
    memfree: int
    memtotal: int
    cpuutil: int


aruba_instant_wlc_aps_stats_defaults_levels: APStats = {
    "util": ("fixed", (80.0, 90.0)),
    "mem_used": ("fixed", (90.0, 95.0)),
    "ap_clients": ("fixed", (50, 100)),
    "radios": {
        "radio_0": {"power": ("fixed", (20.0, 30.0)), "noise": ("fixed", (-60.0, -40.0)), "utilization": ("fixed", (80, 90))},
        "radio_1": {"power": ("fixed", (20.0, 30.0)), "noise": ("fixed", (-60.0, -40.0)), "utilization": ("fixed", (80, 90))},
    },
}

Section = dict[str, WLCAp]
SectionApClients = dict[str, int]
SectionRadios = dict[str, dict[str, dict[str, str | int]]]


def check_aruba_instant_wlc_radios(
    radio_name: str,
    radio_data: dict[str, str | int],
    radio_params: dict[str, FixedLevelsT[float] | NoLevelsT] | None = None,
) -> CheckResult:
    status = radio_data["status"]
    channel = radio_data["channel"]
    power = float(radio_data["power"])
    noise = float(radio_data["noise"])
    utilization = float(radio_data["utilization"])
    mode = radio_data["mode"]

    if status == 1:
        state = State.OK
        status_text = f"Radio {radio_name} up"
    elif status == 2:
        state = State.CRIT
        status_text = f"Radio {radio_name} down"
    else:
        state = State.UNKNOWN
        status_text = f"Radio {radio_name} status: {status}"

    yield Result(
        state=state,
        summary=(
            f"{status_text}, "
            f"Channel: {channel}, "
            f"Mode: {mode}"
        ),
    )
    yield from check_levels(
        utilization,
        levels_upper=radio_params.get("utilization") if radio_params else ("no_levels", None),
        metric_name=f"channel_utilization_{radio_name}",
        render_func=lambda v: f"{v:.1f}%",
        label="Utilization",
        boundaries=(0, 100),
    )

    yield from check_levels(
        power,
        levels_upper=radio_params.get("power") if radio_params else ("no_levels", None),
        metric_name=f"transmit_power_{radio_name}",
        render_func=lambda v: f"{v:.1f} dBm",
        label="Transmit Power",
        boundaries=(0, 100),
    )

    yield from check_levels(
        noise,
        levels_upper=radio_params.get("noise") if radio_params else ("no_levels", None),
        metric_name=f"noise_floor_{radio_name}",
        render_func=lambda v: f"{v:.1f} dBm",
        label="Noise Floor",
        boundaries=(-100, 0),
    )


def parse_aruba_instant_wlc_aps(
    string_table: StringTable,
) -> Section:
    """parse data into named tuple"""
    return {
        ap_name: WLCAp(
            status=ap_status,
            ip_addr=ap_ip,
            model=ap_model,
            serial=ap_serial,
            role=ap_role,
            uptime=int(ap_uptime),
            memfree=int(ap_memfree),
            memtotal=int(ap_memtotal),
            cpuutil=int(ap_cpuutil),
        )
        for (
            ap_name,
            ap_status,
            ap_ip,
            ap_model,
            ap_serial,
            ap_role,
            ap_uptime,
            ap_memfree,
            ap_memtotal,
            ap_cpuutil,
        ) in string_table
    }


snmp_section_aruba_instant_wlc_aps = SimpleSNMPSection(
    name="aruba_instant_wlc_aps",
    parse_function=parse_aruba_instant_wlc_aps,
    detect=DETECT_ARUBA_INSTANT_WLC,
    fetch=SNMPTree(
        base=".1.3.6.1.4.1.14823.2.3.3.1.2.1.1",
        oids=[
            "2",  # aiAPName
            "11",  # aiAPStatus
            "3",  # aiAPIpAddress
            "6",  # aiAPModelName
            "4",  # aiAPSerialNumber
            "13",  # aiAPRole
            "9",  # aiAPUptime
            "8",  # aiAPMemfree
            "10",  # aiAPMemtotal
            "7",  # aiAPCPUUtil
        ],
    ),
)


def discover_aruba_instant_wlc_aps(
    section_aruba_instant_wlc_aps: Section | None,
    section_aruba_instant_wlc_ap_clients: SectionApClients | None,
    section_aruba_instant_wlc_radios: SectionRadios | None,
) -> DiscoveryResult:
    """one service per AP"""
    if not section_aruba_instant_wlc_aps:
        return

    for ap_name, ap_data in section_aruba_instant_wlc_aps.items():
        if ap_data.status == "1":
            yield Service(item=ap_name)


def check_aruba_instant_wlc_aps(
    item: str,
    params: APStats,
    section_aruba_instant_wlc_aps: Section | None,
    section_aruba_instant_wlc_ap_clients: SectionApClients | None,
    section_aruba_instant_wlc_radios: SectionRadios | None,
) -> CheckResult:
    """check state of AP"""
    if not section_aruba_instant_wlc_aps:
        return

    map_state = {
        "1": (0, "up"),
        "2": (2, "down"),
    }

    ap_data = section_aruba_instant_wlc_aps.get(item)
    if not ap_data:
        return

    state, state_readable = map_state[ap_data.status]
    infotext = f"Status: {state_readable}"
    yield Result(
        state=State(state),
        summary=infotext,
    )
    if ap_data.uptime:
        yield from uptime.check({}, uptime.Section(float(ap_data.uptime) / 100, None))

    if ap_data.cpuutil:
        yield from check_levels(
            ap_data.cpuutil,
            levels_upper=params.get("util") if params else ("no_levels", None),
            metric_name="util",
            label="Total CPU",
            render_func=lambda v: f"{v:.1f}%",
            boundaries=(0, 100),
        )
    if ap_data.memtotal and ap_data.memfree:
        memused = 100 - (ap_data.memfree / (ap_data.memtotal / 100))
        yield from check_levels(
            memused,
            levels_upper=params.get("mem_used") if params else ("no_levels", None),
            metric_name="perc",
            label="Memory used",
            render_func=lambda v: f"{v:.1f}%",
            boundaries=(0, 100),
        )

    if isinstance(section_aruba_instant_wlc_ap_clients, dict) and (
        ap_clients := section_aruba_instant_wlc_ap_clients.get(item)
    ):
        yield from check_levels(
            float(ap_clients),
            levels_upper=params.get("ap_clients") if params else ("no_levels", None),
            metric_name="clients",
            label="Number of clients",
        )

    if isinstance(section_aruba_instant_wlc_radios, dict) and (
        ap_radios := section_aruba_instant_wlc_radios.get(item)
    ):
        for radio_name, radio_data in ap_radios.items():
            yield from check_aruba_instant_wlc_radios(
                radio_name=radio_name,
                radio_data=radio_data,
                radio_params=params.get("radios", {}).get(f"radio_{radio_name}"),
            )


check_plugin_aruba_instant_wlc_aps = CheckPlugin(
    name="aruba_instant_wlc_aps",
    sections=[
        "aruba_instant_wlc_aps",
        "aruba_instant_wlc_ap_clients",
        "aruba_instant_wlc_radios",
    ],
    service_name="AP %s",
    discovery_function=discover_aruba_instant_wlc_aps,
    check_function=check_aruba_instant_wlc_aps,
    check_default_parameters=aruba_instant_wlc_aps_stats_defaults_levels,
    check_ruleset_name="aruba_instant_wlc_aps"
)
