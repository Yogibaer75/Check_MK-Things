#!/usr/bin/env python3
"""Dell ME4 check parameters"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from cmk.rulesets.v1 import Help, Title
from cmk.rulesets.v1.form_specs import (
    DefaultValue,
    DictElement,
    Dictionary,
    Integer,
    LevelDirection,
    SimpleLevels,
    SingleChoice,
    SingleChoiceElement,
)
from cmk.rulesets.v1.rule_specs import CheckParameters, HostAndItemCondition, Topic


def _parameter_form_fans() -> Dictionary:
    return Dictionary(
        elements={
            "levels": DictElement(
                parameter_form=SimpleLevels(
                    title=Title("Upper levels for the fan speed"),
                    form_spec_template=Integer(unit_symbol="rpm"),
                    level_direction=LevelDirection.UPPER,
                    prefill_fixed_levels=DefaultValue((8000, 9000)),
                ),
            ),
            "levels_lower": DictElement(
                parameter_form=SimpleLevels(
                    title=Title("Lower levels for the fan speed"),
                    form_spec_template=Integer(unit_symbol="rpm"),
                    level_direction=LevelDirection.LOWER,
                    prefill_fixed_levels=DefaultValue((1500, 1000)),
                ),
            ),
        },
    )


rule_spec_dell_powervault_me4_fans = CheckParameters(
    name="dell_powervault_me4_fans",
    title=Title("Dell Powervault ME4 fans"),
    topic=Topic.SERVER_HARDWARE,
    condition=HostAndItemCondition(item_title=Title("Fan")),
    parameter_form=_parameter_form_fans,
)


def _parameter_form_ports() -> Dictionary:
    return Dictionary(
        elements={
            "state": DictElement(
                parameter_form=SingleChoice(
                    title=Title("Expected health state"),
                    help_text=Help(
                        "Without this rule the state found during the service discovery is expected."
                    ),
                    elements=[
                        SingleChoiceElement(name="ok", title=Title("OK")),
                        SingleChoiceElement(name="degraded", title=Title("Degraded")),
                        SingleChoiceElement(name="fault", title=Title("Fault")),
                        SingleChoiceElement(name="unknown", title=Title("Unknown")),
                        SingleChoiceElement(name="disconnected", title=Title("Disconnected")),
                    ],
                    prefill=DefaultValue("ok"),
                ),
            ),
        },
    )


rule_spec_dell_powervault_me4_ports = CheckParameters(
    name="dell_powervault_me4_ports",
    title=Title("Dell Powervault ME4 ports"),
    topic=Topic.SERVER_HARDWARE,
    condition=HostAndItemCondition(item_title=Title("Port")),
    parameter_form=_parameter_form_ports,
)
