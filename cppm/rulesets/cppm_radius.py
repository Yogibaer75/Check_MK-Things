#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from cmk.rulesets.v1 import Title  # type: ignore[import]
from cmk.rulesets.v1.form_specs import (  # type: ignore[import]
    DictElement,
    Dictionary,
    InputHint,
    Integer,
    LevelDirection,
    SimpleLevels,
    String,
    migrate_to_integer_simple_levels,
)
from cmk.rulesets.v1.rule_specs import (  # type: ignore[import]
    CheckParameters,
    HostAndItemCondition,
    LengthInRange,
    Topic,
)


def _parameter_valuespec_cppm_radius():
    return Dictionary(
        elements={
            "failure": DictElement(
                parameter_form=SimpleLevels[int](
                    title=Title("Failed authentications"),
                    level_direction=LevelDirection.UPPER,
                    form_spec_template=Integer(),
                    migrate=migrate_to_integer_simple_levels,
                    prefill_fixed_levels=InputHint(value=(15, 30)),
                )
            ),
            "time": DictElement(
                parameter_form=SimpleLevels[int](
                    title=Title("Total authentication time"),
                    level_direction=LevelDirection.UPPER,
                    form_spec_template=Integer(),
                    migrate=migrate_to_integer_simple_levels,
                    prefill_fixed_levels=InputHint(value=(15, 30)),
                )
            ),
        },
    )


rule_spec_cppm_radius = CheckParameters(
    name="cppm_radius",
    title=Title("CPPM Radius Status"),
    topic=Topic.NETWORKING,
    condition=HostAndItemCondition(
        item_title=Title("Radius source"),
        item_form=String(custom_validate=(LengthInRange(min_value=1),)),
    ),
    parameter_form=_parameter_valuespec_cppm_radius,
)
