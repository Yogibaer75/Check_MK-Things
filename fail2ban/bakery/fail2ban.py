#!/usr/bin/env python3
"""Bakery plugin for the fail2ban agent plugin"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from pathlib import Path

from cmk.bakery.v2_unstable import OS, BakeryPlugin, FileGenerator, Plugin  # type: ignore[import]
from pydantic import BaseModel


class Config(BaseModel):
    """Parameters of the agent rule"""

    deploy: bool


def get_fail2ban_files(conf: Config) -> FileGenerator:
    """insert the shell script into the Linux agent"""
    if not conf.deploy:
        return

    yield Plugin(base_os=OS.LINUX, source=Path("fail2ban"))


bakery_plugin_fail2ban = BakeryPlugin(
    name="fail2ban",
    parameter_parser=Config.model_validate,
    default_parameters=None,
    files_function=get_fail2ban_files,
)
