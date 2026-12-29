#!/usr/bin/env python3
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from cmk.graphing.v1 import Title, graphs, metrics, translations  # type: ignore[import]

translation_cppm_disk = translations.Translation(
    name="cppm_disk",
    check_commands=[
        translations.PassiveCheck("cppm_disk"),
    ],
    translations={
        "fs_free": translations.ScaleBy(1048576),
        "fs_size": translations.ScaleBy(1048576),
        "fs_used": translations.ScaleBy(1048576),
        "growth": translations.RenameToAndScaleBy(
            "fs_growth",
            12.136296296296296,
        ),
        "overprovisioned": translations.ScaleBy(1048576),
        "reserved": translations.ScaleBy(1048576),
        "trend": translations.RenameToAndScaleBy(
            "fs_trend",
            12.136296296296296,
        ),
        "trend_hoursleft": translations.ScaleBy(3600),
        "uncommitted": translations.ScaleBy(1048576),
        "~(?!inodes_used|fs_size|growth|trend|reserved|fs_free|fs_provisioning|uncommitted|overprovisioned|dedup_rate|file_count|fs_used_percent).*$": translations.RenameToAndScaleBy(
            "fs_used",
            1048576,
        ),
    },
)

metric_cppm_success = metrics.Metric(
    name="cppm_success",
    title=Title("Successful authentications"),
    unit=metrics.Unit(metrics.SINotation("")),
    color=metrics.Color.DARK_CYAN,
)

metric_cppm_failure = metrics.Metric(
    name="cppm_failure",
    title=Title("Failed authentications"),
    unit=metrics.Unit(metrics.SINotation("")),
    color=metrics.Color.DARK_RED,
)

metric_cppm_count = metrics.Metric(
    name="cppm_count",
    title=Title("Total authentications"),
    unit=metrics.Unit(metrics.SINotation("")),
    color=metrics.Color.DARK_BLUE,
)

metric_cppm_time = metrics.Metric(
    name="cppm_time",
    title=Title("Time taken for authentications"),
    unit=metrics.Unit(metrics.DecimalNotation("ms")),
    color=metrics.Color.DARK_GREEN,
)

metric_cppm_auth_time = metrics.Metric(
    name="cppm_auth_time",
    title=Title("Authentication time"),
    unit=metrics.Unit(metrics.DecimalNotation("ms")),
    color=metrics.Color.GREEN,
)

metric_cppm_service_policy_eval_time = metrics.Metric(
    name="cppm_service_policy_eval_time",
    title=Title("Service policy evaluation time"),
    unit=metrics.Unit(metrics.DecimalNotation("ms")),
    color=metrics.Color.YELLOW,
)

metric_cppm_policy_eval_time = metrics.Metric(
    name="cppm_policy_eval_time",
    title=Title("Policy evaluation time"),
    unit=metrics.Unit(metrics.DecimalNotation("ms")),
    color=metrics.Color.ORANGE,
)

graph_cppm_authentications = graphs.Graph(
    name="cppm_authentications",
    title=Title("Authentication Counters"),
    simple_lines=["cppm_count"],
    compound_lines=["cppm_failure", "cppm_success"],
)

graph_cppm_authentications_time = graphs.Graph(
    name="cppm_authentications_time",
    title=Title("Authentication Times"),
    simple_lines=["cppm_time"],
    compound_lines=[
        "cppm_service_policy_eval_time",
        "cppm_policy_eval_time",
        "cppm_auth_time",
    ],
)
