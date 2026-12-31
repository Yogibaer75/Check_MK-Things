#!/usr/bin/env python3
"""Ruleset definition for Windows firewall status check"""

# (c) Andreas Doehler 'andreas.doehler@bechtle.com'
# License: GNU General Public License v2

from cmk.rulesets.v1 import Help, Label, Title  # type: ignore[import]
from cmk.rulesets.v1.form_specs import (  # type: ignore[import]
    DictElement,
    Dictionary,
    List,
    SingleChoice,
    SingleChoiceElement,
    String,
    validators,
)
from cmk.rulesets.v1.rule_specs import CheckParameters, HostCondition, Topic  # type: ignore[import]


def _migrate_tuple(value) -> dict:
    if isinstance(value, list):
        if all(isinstance(item, dict) for item in value):
            return value
        rule = []
        for item in value:
            if isinstance(item, tuple) and len(item) == 4:
                state = item[1]
                if state:
                    state = "Enabled"
                else:
                    state = "Disabled"

                entry = {
                    "profile": item[0],
                    "state": state,
                    "incomming_action": item[2],
                    "outgoing_action": item[3],
                }
                rule.append(entry)
        return rule
    return value


def _parameter_valuespec_win_firewall_status():
    return Dictionary(
        elements={
            "profiles": DictElement(
                parameter_form=List(
                    title=Title("Firewall Profile configuration"),
                    help_text=Help("Please select the appropriate profile configuration."),
                    add_element_label=Label("Add profile"),
                    remove_element_label=Label("Remove profile"),
                    no_element_label=Label("No profile selected"),
                    migrate=_migrate_tuple,
                    element_template=Dictionary(
                        elements={
                            "profile": DictElement(
                                parameter_form=String(
                                    title=Title("Profile name"),
                                    custom_validate=(
                                        validators.LengthInRange(min_value=1),
                                    ),
                                    help_text=Help("Name of the firewall profile."),
                                ),
                            ),
                            "state": DictElement(
                                parameter_form=SingleChoice(
                                    title=Title("State"),
                                    help_text=Help("Profile state enabled or disabled"),
                                    elements=[
                                        SingleChoiceElement(
                                            name="Enabled",
                                            title=Title("Enabled"),
                                        ),
                                        SingleChoiceElement(
                                            name="Disabled",
                                            title=Title("Disabled"),
                                        ),
                                    ],
                                ),
                            ),
                            "incomming_action": DictElement(
                                parameter_form=SingleChoice(
                                    title=Title("Incomming Action"),
                                    help_text=Help(
                                        "Default behaviour for incomming traffic."
                                    ),
                                    elements=[
                                        SingleChoiceElement(
                                            name="Block",
                                            title=Title("Block"),
                                        ),
                                        SingleChoiceElement(
                                            name="Allow",
                                            title=Title("Allow"),
                                        ),
                                    ],
                                ),
                            ),
                            "outgoing_action": DictElement(
                                parameter_form=SingleChoice(
                                    title=Title("Outgoing Action"),
                                    help_text=Help(
                                        "Default behaviour for outgoing traffic."
                                    ),
                                    elements=[
                                        SingleChoiceElement(
                                            name="Block",
                                            title=Title("Block"),
                                        ),
                                        SingleChoiceElement(
                                            name="Allow",
                                            title=Title("Allow"),
                                        ),
                                    ],
                                ),
                            ),
                        },
                    ),
                ),
            ),
        }
    )


rule_spec_win_firewall_status = CheckParameters(
    name="win_firewall_status",
    title=Title("Windows Firewall Status"),
    topic=Topic.OPERATING_SYSTEM,
    condition=HostCondition(),
    parameter_form=_parameter_valuespec_win_firewall_status,
)
