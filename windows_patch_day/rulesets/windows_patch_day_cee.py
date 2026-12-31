#!/usr/bin/env python3
"""Windows last update bakery ruleset"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from cmk.rulesets.v1 import Help, Label, Title  # type: ignore[import]
from cmk.rulesets.v1.form_specs import (  # type: ignore[import]
    BooleanChoice,
    DefaultValue,
    DictElement,
    Dictionary,
    Integer,
    List,
    MatchingScope,
    RegularExpression,
)
from cmk.rulesets.v1.rule_specs import AgentConfig, Topic  # type: ignore[import]


def _migrate_deploy(value: object) -> dict[str, object]:
    """rules created before version 2.3.0 have no "deploy" switch, None means disabled"""
    if not isinstance(value, dict):
        return {"deploy": bool(value)}
    return value if "deploy" in value else {"deploy": True, **value}


def _valuespec_agent_config_windows_patch_day():
    return Dictionary(
        title=Title("Windows Patch Day (Windows)"),
        help_text=Help(
            "This will deploy the agent plugin <tt>windows_patch_day.ps1</tt> to check the Windows "
            "update installation time. As option you can set the maximum amount of updates in "
            "history that should be transfered. It is also possible to filter unwanted update "
            "entries like the daily Windows Defender Pattern updates."
        ),
        migrate=_migrate_deploy,
        elements={
            "deploy": DictElement(
                parameter_form=BooleanChoice(
                    label=Label("Deploy Windows Patch day plugin"),
                ),
                required=True,
            ),
            "updatecount": DictElement(
                parameter_form=Integer(
                    title=Title("Update history count"),
                    prefill=DefaultValue(40),
                )
            ),
            "filterstring": DictElement(
                parameter_form=List(
                    title=Title("Unwanted updates (Prefix Match)"),
                    help_text=Help(
                        "Prefix matching the begining of the installed update name. "
                        "One line for every update."
                    ),
                    element_template=RegularExpression(
                        title=Title("Pattern"),
                        predefined_help_text=MatchingScope.INFIX,
                    ),
                    add_element_label=Label("Add new pattern"),
                ),
            ),
        },
    )


rule_spec_agent_config_windows_patch_day = AgentConfig(
    title=Title("Windows Patch Day"),
    topic=Topic.WINDOWS,
    name="windows_patch_day",
    parameter_form=_valuespec_agent_config_windows_patch_day,
)
