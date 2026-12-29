#!/usr/bin/env python3
"""Bakery plugin for Windows firewall check deployment"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from pathlib import Path

from cmk.bakery.v2_unstable import OS, BakeryPlugin, FileGenerator, Plugin  # type: ignore[import]
from pydantic import BaseModel


class Config(BaseModel):
    """Parameters of the agent rule"""

    deploy: bool = False


def get_win_firewall_status_files(conf: Config) -> FileGenerator:
    """select and integrate plugin into agent"""
    if not conf.deploy:
        return
    yield Plugin(base_os=OS.WINDOWS, source=Path("win_firewall_status.ps1"))


bakery_plugin_win_firewall_status = BakeryPlugin(
    name="win_firewall_status",
    parameter_parser=Config.model_validate,
    default_parameters=None,
    files_function=get_win_firewall_status_files,
)
