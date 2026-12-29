#!/usr/bin/env python3
"""Netbackup job status bakery plugin"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from pathlib import Path

from cmk.bakery.v2_unstable import OS, BakeryPlugin, FileGenerator, Plugin, PluginConfig  # type: ignore[import]
from pydantic import BaseModel


class Config(BaseModel):
    """Parameters of the agent rule"""

    deploy: bool = False
    errorpath: str = "C:\\\\Program Files\\\\Veritas\\\\NetBackup\\\\bin\\\\admincmd\\\\"


def get_netbackup_files(conf: Config) -> FileGenerator:
    """generate cfg and insert ps1 script into agent"""

    if not conf.deploy:
        return

    yield Plugin(base_os=OS.WINDOWS, source=Path("netbackup_jobs.ps1"))

    cfg_lines = [f"errorpath={conf.errorpath}"]

    yield PluginConfig(
        base_os=OS.WINDOWS,
        lines=cfg_lines,
        target=Path("netbackup.cfg"),
    )


bakery_plugin_netbackup = BakeryPlugin(
    name="netbackup",
    parameter_parser=Config.model_validate,
    default_parameters=None,
    files_function=get_netbackup_files,
)
