#!/usr/bin/env python3
"""Windows last update installed check"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

# Example Output:
# <<<windows_patch_day:sep(124)>>>
# 2024-04 Kumulatives Update für Windows 11 Version 23H2 für x64-basierte Systeme (KB5036980)|04/26/2024 20:07:35|2
# 2024-04 Kumulatives Update für Windows 11 Version 23H2 für x64-basierte Systeme (KB5036980)|04/14/2024 06:40:06|2

import datetime
import time
from collections.abc import Mapping
from typing import Any, NamedTuple

from cmk.agent_based.v2 import (  # type: ignore[import]
    AgentSection,
    Attributes,
    CheckPlugin,
    CheckResult,
    DiscoveryResult,
    FixedLevelsT,
    InventoryPlugin,
    InventoryResult,
    NoLevelsT,
    Result,
    Service,
    State,
    StringTable,
    check_levels,
)

Levels = NoLevelsT | FixedLevelsT[float]

PatchDayParams = Mapping[str, Levels]

windows_patch_day_default_params: PatchDayParams = {
    "levels": ("no_levels", None),
}


class WinPatchday(NamedTuple):
    """one update"""

    name: str
    date: str
    result: str


Section = list[WinPatchday]


def parse_windows_patch_day(string_table: StringTable) -> Section:
    """parse raw data into list of named tuples"""
    updates: Section = []
    if string_table[0][0] == "No updates found":
        return [WinPatchday("No Updates found", "01/01/2024", "2")]
    for name, date, result in string_table:
        if name == "" or date == "" or result == "":
            return [WinPatchday("No Updates found", "01/01/2024", "2")]
        updates.append(WinPatchday(name, date, result))
    return updates


agent_section_windows_patch_day = AgentSection(
    name="windows_patch_day",
    parse_function=parse_windows_patch_day,
    parsed_section_name="windows_patch_day",
)


def discovery_windows_patch_day(section: Section) -> DiscoveryResult:
    """if data is present discover one service"""
    if section:
        yield Service()


def check_windows_patch_day(params: PatchDayParams, section: Section) -> CheckResult:
    """check the status of the last installed updates"""
    if not any(section):
        yield Result(
            state=State(0),
            summary=(
                "No information found for update, "
                "possible new system or major update installed"
            ),
        )
        return

    result_code = {
        0: "Not Started",
        1: "In Progress",
        2: "Succeeded",
        3: "Succeeded with Errors",
        4: "Failed",
        5: "Aborted",
    }

    status = 0
    problem_list: list[str] = []
    success_list: list[str] = []
    date_list: list[datetime.datetime] = []

    for update in section:
        if update.name == "No Updates found":
            yield Result(
                state=State(0),
                summary=(
                    "No information found for updates, "
                    "possible new system or major update installed"
                ),
            )
            return

        timestring = update.date.split(" ")[0]
        install_time = datetime.datetime.strptime(timestring, "%m/%d/%Y")
        date_list.append(install_time)
        if int(update.result) in [1, 2]:
            success_list.append(
                f"{update.date} - {result_code.get(int(update.result))} - {update.name}"
            )
        else:
            problem_list.append(
                f"{update.date} - {result_code.get(int(update.result))} - {update.name}"
            )

    messagetext = (
        "Last updates installed at "
        f"{datetime.datetime.strftime(max(date_list), '%d %b %Y')}"
        " - updates shown since "
        f"{datetime.datetime.strftime(min(date_list), '%d %b %Y')}"
        f" - {len(success_list)} updates installed - "
        f"{len(problem_list)} updates with problems"
    )
    detailstext = (
        f"Problem updates\n{'\n'.join(problem_list)}"
        f"\n\nSucceeded updates\n{'\n'.join(success_list)}"
    )

    yield Result(state=State(status), summary=messagetext, details=detailstext)

    newest_update = (datetime.datetime.now() - max(date_list)).days

    yield from check_levels(
        value=newest_update,
        levels_upper=params.get("levels"),
        metric_name="days",
        label="Newest Update",
        render_func=lambda v: f"{v:.1f} d",
    )


check_plugin_windows_patch_day = CheckPlugin(
    name="windows_patch_day",
    service_name="Patchday",
    check_ruleset_name="windows_patch_day",
    sections=["windows_patch_day"],
    check_default_parameters=windows_patch_day_default_params,
    discovery_function=discovery_windows_patch_day,
    check_function=check_windows_patch_day,
)

# Date formats of the inventory entry (rule "Windows patch day inventory"), the
# same as in linux_patch_day. Numbers only: month names would depend on the
# locale of the Checkmk server.
DEFAULT_DATE_FORMAT = "iso"
DATE_FORMATS: dict[str, str] = {
    "us": "%m/%d/%Y %H:%M:%S",
    "us_short": "%m/%d/%Y",
    "iso": "%Y-%m-%d %H:%M:%S",
    "german": "%d.%m.%Y %H:%M:%S",
    "british": "%d/%m/%Y %H:%M:%S",
}


def _update_epoch(date: str) -> int | None:
    """Agent date "MM/DD/YYYY HH:MM:SS" (UTC, as Windows Update reports it) as
    epoch; a date without time counts as midnight UTC. None if unparsable."""
    for fmt in DATE_FORMATS.values():
        try:
            date_time = time.strptime(date, fmt)
            return int(time.mktime(date_time))
        except ValueError:
            pass
    return None


def inventory_windows_patch_day(params: Mapping[str, Any], section: Section) -> InventoryResult:
    """only the date and time of the last successful update (result 2), as text in
    the node "Software > Operating system > Patchday": local time of the Checkmk
    server, in the format of the rule"""
    epochs = [
        epoch
        for update in section
        if update.name != "No Updates found" and update.result.strip() == "2"
        if (epoch := _update_epoch(update.date)) is not None
    ]
    if epochs:
        date_format = DATE_FORMATS.get(
            str(params.get("date_format")), DATE_FORMATS[DEFAULT_DATE_FORMAT]
        )
        yield Attributes(
            path=["software", "os", "patchday"],
            inventory_attributes={
                "last_update": time.strftime(date_format, time.localtime(max(epochs)))
            },
        )


inventory_plugin_windows_patch_day = InventoryPlugin(
    name="windows_patch_day",
    inventory_function=inventory_windows_patch_day,
    inventory_default_parameters={"date_format": DEFAULT_DATE_FORMAT},
    inventory_ruleset_name="windows_patch_day_inventory",
)
