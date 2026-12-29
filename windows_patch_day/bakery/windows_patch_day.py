#!/usr/bin/env python3
"""Windows last update bakery plugin"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from pathlib import Path

from cmk.bakery.v2_unstable import OS, BakeryPlugin, FileGenerator, Plugin, PluginConfig  # type: ignore[import]
from pydantic import BaseModel


class Config(BaseModel):
    """Parameters of the agent rule"""

    deploy: bool = False
    updatecount: int = 30
    filterstring: list[str] = ["XXXXXX"]


def get_windows_patch_day_files(conf: Config) -> FileGenerator:
    """generate cfg and insert ps1 script into agent"""

    if not conf.deploy:
        return

    yield Plugin(base_os=OS.WINDOWS, source=Path("windows_patch_day.ps1"))

    filterstring = "|".join(conf.filterstring)
    cfg_lines = [f"updatecount={conf.updatecount}", f"filterstring={filterstring}"]

    yield PluginConfig(
        base_os=OS.WINDOWS,
        lines=cfg_lines,
        target=Path("windows_patch_day.cfg"),
    )


bakery_plugin_windows_patch_day = BakeryPlugin(
    name="windows_patch_day",
    parameter_parser=Config.model_validate,
    default_parameters=None,
    files_function=get_windows_patch_day_files,
)
