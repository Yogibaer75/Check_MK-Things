#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from cmk.rulesets.v1 import Title  # type: ignore[import]
from cmk.rulesets.v1.form_specs import (  # type: ignore[import]
    DefaultValue,
    DictElement,
    Dictionary,
    Integer,
    SingleChoice,
    SingleChoiceElement,
)
from cmk.rulesets.v1.rule_specs import (  # type: ignore[import]
    CheckParameters,
    HostCondition,
    Topic,
)


def _parameter_valuespec_cppm_cluster():
    return Dictionary(
        elements={
            "wanted_type": DictElement(
                parameter_form=SingleChoice(
                    title=Title("Node type"),
                    elements=[
                        SingleChoiceElement(
                            name="Publisher",
                            title=Title("Publisher"),
                        ),
                        SingleChoiceElement(
                            name="Subscriber",
                            title=Title("Subscriber"),
                        ),
                        SingleChoiceElement(
                            name="ignore",
                            title=Title("ignore"),
                        ),
                    ],
                    prefill=DefaultValue("Publisher"),
                ),
            ),
            "num_of_nodes": DictElement(
                parameter_form=Integer(
                    title=Title("Number of nodes"),
                    prefill=DefaultValue(2),
                ),
            ),
        },
        ignored_elements=("node",),
    )


rule_spec_cppm_cluster = CheckParameters(
    name="cppm_cluster",
    title=Title("CPPM Cluster Status"),
    topic=Topic.NETWORKING,
    condition=HostCondition(),
    parameter_form=_parameter_valuespec_cppm_cluster,
)
