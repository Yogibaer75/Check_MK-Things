#!/usr/bin/env python3

from cmk.agent_based.v2 import (  # type: ignore
    any_of,
    startswith,
)

DETECT_ARUBA_INSTANT_WLC = any_of(
    startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.2.111"),
    startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.2.134"),
    startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.2.137"),
    startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.2.161"),
    startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.2.71"),
    startswith(".1.3.6.1.2.1.1.2.0", ".1.3.6.1.4.1.14823.1.2.87"),
)
