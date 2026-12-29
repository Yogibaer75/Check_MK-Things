#!/usr/bin/env python3
"""Extreme VSP CPU utilization parameters"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>
# License: GNU General Public License v2

from cmk.rulesets.v1 import Title
from cmk.rulesets.v1.form_specs import (
    DefaultValue,
    DictElement,
    Dictionary,
    LevelDirection,
    Percentage,
    SimpleLevels,
)
from cmk.rulesets.v1.rule_specs import CheckParameters, HostCondition, Topic


def _parameter_form_extreme_vsp_cpu() -> Dictionary:
    return Dictionary(
        elements={
            "cpu_util": DictElement(
                parameter_form=SimpleLevels(
                    title=Title("Upper levels for the CPU utilization"),
                    form_spec_template=Percentage(),
                    level_direction=LevelDirection.UPPER,
                    prefill_fixed_levels=DefaultValue((80.0, 90.0)),
                ),
                required=True,
            ),
        },
    )


rule_spec_extreme_vsp_cpu = CheckParameters(
    name="extreme_vsp_cpu",
    title=Title("Extreme VSP CPU utilization"),
    topic=Topic.NETWORKING,
    condition=HostCondition(),
    parameter_form=_parameter_form_extreme_vsp_cpu,
)
