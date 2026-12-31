#!/usr/bin/env python3
"""Bakery plugin for Windows firewall check deployment"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from pathlib import Path
from typing import Any

from cmk.base.plugins.bakery.bakery_api.v1 import (  # type: ignore[import]
    FileGenerator,
    OS,
    Plugin,
    register,
)


def get_win_firewall_status_files(conf: dict[str, Any]) -> FileGenerator:
    """select and integrate plugin into agent"""
    # rules created before version 2.4.0 contain only True or None
    deploy = conf.get("deploy") if isinstance(conf, dict) else conf
    if not deploy:
        return
    yield Plugin(base_os=OS.WINDOWS, source=Path("win_firewall_status.ps1"))


register.bakery_plugin(
    name="win_firewall_status",
    files_function=get_win_firewall_status_files,
)
