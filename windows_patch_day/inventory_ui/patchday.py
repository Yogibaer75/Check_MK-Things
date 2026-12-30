#!/usr/bin/env python3
"""HW/SW inventory node "Software > Operating system > Patchday".

The same definition ships with linux_patch_day: both write the same path, and
the GUI uses the first definition it finds, so keep both files identical.
The plugins store the date as text, already formatted (rule "... patch day
inventory"), so the node shows it as it is.
cmk.inventory_ui.v1_unstable is new in Checkmk 2.5 and may still change.
"""

from cmk.inventory_ui.v1_unstable import Node, TextField, Title

node_software_os_patchday = Node(
    name="software_os_patchday",
    path=["software", "os", "patchday"],
    title=Title("Patchday"),
    attributes={
        "last_update": TextField(Title("Last Update")),
    },
)
