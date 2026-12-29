#!/usr/bin/env python3
"""Windows dedup status plugin"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from pathlib import Path

from cmk.bakery.v2_unstable import OS, BakeryPlugin, FileGenerator, Plugin  # type: ignore[import]
from pydantic import BaseModel


class Config(BaseModel):
    """Parameters of the agent rule"""

    deploy: bool = False


def get_windows_dedup_files(conf: Config) -> FileGenerator:
    """insert ps1 script into agent"""

    if not conf.deploy:
        return

    yield Plugin(base_os=OS.WINDOWS, source=Path("windows_dedup.ps1"))


bakery_plugin_windows_dedup = BakeryPlugin(
    name="windows_dedup",
    parameter_parser=Config.model_validate,
    default_parameters=None,
    files_function=get_windows_dedup_files,
)
