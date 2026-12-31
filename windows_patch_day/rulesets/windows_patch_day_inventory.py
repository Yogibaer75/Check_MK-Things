#!/usr/bin/env python3
"""Parameters of the HW/SW inventory entry Patchday > Last Update."""

from cmk.rulesets.v1 import Help, Title  # type: ignore[import]
from cmk.rulesets.v1.form_specs import (  # type: ignore[import]
    DefaultValue,
    DictElement,
    Dictionary,
    SingleChoice,
    SingleChoiceElement,
)
from cmk.rulesets.v1.rule_specs import InventoryParameters, Topic  # type: ignore[import]


def _parameter_form() -> Dictionary:
    return Dictionary(
        help_text=Help(
            "Format of the date and time of the last successful patch run in the HW/SW "
            "inventory (Software > Operating system > Patchday > Last Update). It is "
            "stored as text in this format, in the local time of the Checkmk server, "
            "and shown as it is. Without a rule the ISO format is used, the only "
            "one that sorts chronologically in views."
        ),
        elements={
            "date_format": DictElement(
                parameter_form=SingleChoice(
                    title=Title("Date format"),
                    elements=[
                        SingleChoiceElement(
                            name="german", title=Title("German: 31.12.2026 23:59:59")
                        ),
                        SingleChoiceElement(name="iso", title=Title("ISO: 2026-12-31 23:59:59")),
                        SingleChoiceElement(name="us", title=Title("US: 12/31/2026 23:59:59")),
                        SingleChoiceElement(
                            name="british", title=Title("British: 31/12/2026 23:59:59")
                        ),
                    ],
                    prefill=DefaultValue("iso"),
                ),
                required=True,
            ),
        },
    )


rule_spec_windows_patch_day_inventory = InventoryParameters(
    name="windows_patch_day_inventory",
    title=Title("Windows patch day inventory"),
    topic=Topic.OPERATING_SYSTEM,
    parameter_form=_parameter_form,
)
