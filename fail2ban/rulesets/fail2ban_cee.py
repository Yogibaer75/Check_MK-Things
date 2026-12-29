#!/usr/bin/env python3
"""Agent rule for the fail2ban agent plugin"""

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from cmk.rulesets.v1 import Help, Label, Title
from cmk.rulesets.v1.form_specs import (
    BooleanChoice,
    DefaultValue,
    DictElement,
    Dictionary,
)
from cmk.rulesets.v1.rule_specs import AgentConfig, Topic


def _agent_config_fail2ban() -> Dictionary:
    return Dictionary(
        help_text=Help(
            "This rule deploys the agent plugin <tt>fail2ban</tt> to monitor the "
            "banned and failed IPs of all fail2ban jails."
        ),
        elements={
            "deploy": DictElement(
                parameter_form=BooleanChoice(
                    label=Label("Deploy fail2ban plugin"),
                    prefill=DefaultValue(True),
                ),
                required=True,
            ),
        },
    )


rule_spec_agent_config_fail2ban = AgentConfig(
    name="fail2ban",
    title=Title("Fail2ban jails (Linux)"),
    topic=Topic.LINUX,
    parameter_form=_agent_config_fail2ban,
)
