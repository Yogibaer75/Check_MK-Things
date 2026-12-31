#!/usr/bin/env python3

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


def get_arcserve_udp_files(conf: dict[str, Any]) -> FileGenerator:
    """insert ps1 script into agent"""

    # rules created with the old GUI API contain only True or None
    deploy = conf.get("deploy") if isinstance(conf, dict) else conf
    if not deploy:
        return

    yield Plugin(base_os=OS.WINDOWS, source=Path("arcserve_udp.ps1"))


register.bakery_plugin(
    name="arcserve_udp",
    files_function=get_arcserve_udp_files,
)
