#!/usr/bin/env python3
"""Aruba Instant WLAN access point rule set"""
# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from cmk.rulesets.v1 import Help, Title
from cmk.rulesets.v1.form_specs import (
    DictElement,
    Dictionary,
    Float,
    InputHint,
    LevelDirection,
    SimpleLevels,
    String,
)
from cmk.rulesets.v1.form_specs.validators import LengthInRange
from cmk.rulesets.v1.rule_specs import (
    CheckParameters,
    HostAndItemCondition,
    Topic,
)

# aruba_instant_wlc_aps_stats_defaults_levels = {
#     "util": ("fixed", (80.0, 90.0)),
#     "mem_used": ("fixed", (90.0, 95.0)),
#     "ap_clients": ("fixed", (50, 100)),
#     "radios": {
#         "radio_0": {"power": ("fixed", (20.0, 30.0)), "noise": ("fixed", (-60.0, -40.0)), "utilization": ("fixed", (80, 90))},
#         "radio_1": {"power": ("fixed", (20.0, 30.0)), "noise": ("fixed", (-60.0, -40.0)), "utilization": ("fixed", (80, 90))},
#     },
# }

def _parameter_valuespec_aruba_instant_wlc_aps_stats() -> Dictionary:
    return Dictionary(
        elements={
            "util": DictElement(
                parameter_form=SimpleLevels(
                    title=Title("CPU utilization levels"),
                    form_spec_template=Float(),
                    prefill_fixed_levels=InputHint((80.0, 90.0)),
                    level_direction=LevelDirection.UPPER,
                ),
            ),
            "mem_used": DictElement(
                parameter_form=SimpleLevels(
                    title=Title("Memory usage levels"),
                    form_spec_template=Float(),
                    prefill_fixed_levels=InputHint((90.0, 95.0)),
                    level_direction=LevelDirection.UPPER,
                ),
            ),
            "ap_clients": DictElement(
                parameter_form=SimpleLevels(
                    title=Title("AP clients levels"),
                    form_spec_template=Float(),
                    prefill_fixed_levels=InputHint((50, 100)),
                    level_direction=LevelDirection.UPPER,
                ),
            ),
            "radios": DictElement(
                parameter_form=Dictionary(
                    title=Title("Single Radio levels"),
                    help_text=Help(
                        "State levels for each radio."
                    ),
                    elements={
                        "radio_0": DictElement(
                            parameter_form=Dictionary(
                                title=Title("Radio 0 levels"),
                                elements={
                                    "radio_name": DictElement(
                                        parameter_form=String(
                                            title=Title("Radio name"),
                                            help_text=Help("Name of the radio to set levels for."),
                                        ),
                                    ),
                                    "power": DictElement(
                                        parameter_form=SimpleLevels(
                                            title=Title("Transmit power levels"),
                                            form_spec_template=Float(),
                                            prefill_fixed_levels=InputHint((20.0, 30.0)),
                                            level_direction=LevelDirection.UPPER,
                                        ),
                                    ),
                                    "noise": DictElement(
                                        parameter_form=SimpleLevels(
                                            title=Title("Noise floor levels"),
                                            form_spec_template=Float(),
                                            prefill_fixed_levels=InputHint((-60.0, -40.0)),
                                            level_direction=LevelDirection.UPPER,
                                        ),
                                    ),
                                    "utilization": DictElement(
                                        parameter_form=SimpleLevels(
                                            title=Title("Radio utilization levels"),
                                            form_spec_template=Float(),
                                            prefill_fixed_levels=InputHint((80, 90)),
                                            level_direction=LevelDirection.UPPER,
                                        ),
                                    ),
                                },
                            ),
                        ),
                        "radio_1": DictElement(
                            parameter_form=Dictionary(
                                title=Title("Radio 1 levels"),
                                elements={
                                    "radio_name": DictElement(
                                        parameter_form=String(
                                            title=Title("Radio name"),
                                            help_text=Help("Name of the radio to set levels for."),
                                        ),
                                    ),
                                    "power": DictElement(
                                        parameter_form=SimpleLevels(
                                            title=Title("Transmit power levels"),
                                            form_spec_template=Float(),
                                            prefill_fixed_levels=InputHint((20.0, 30.0)),
                                            level_direction=LevelDirection.UPPER,
                                        ),
                                    ),
                                    "noise": DictElement(
                                        parameter_form=SimpleLevels(
                                            title=Title("Noise floor levels"),
                                            form_spec_template=Float(),
                                            prefill_fixed_levels=InputHint((-60.0, -40.0)),
                                            level_direction=LevelDirection.UPPER,
                                        ),
                                    ),
                                    "utilization": DictElement(
                                        parameter_form=SimpleLevels(
                                            title=Title("Radio utilization levels"),
                                            form_spec_template=Float(),
                                            prefill_fixed_levels=InputHint((80, 90)),
                                            level_direction=LevelDirection.UPPER,
                                        ),
                                    ),
                                },
                            ),
                        ),
                    },
                ),
            ),
        },
    )


rule_spec_aruba_instant_wlc_aps_stats = CheckParameters(
    name="aruba_instant_wlc_aps",
    title=Title("Aruba Instant WLC AP Stats"),
    topic=Topic.NETWORKING,
    condition=HostAndItemCondition(
        item_title=Title("AP Name"),
        item_form=String(custom_validate=(LengthInRange(min_value=1),),)
    ),
    parameter_form=_parameter_valuespec_aruba_instant_wlc_aps_stats,
)
