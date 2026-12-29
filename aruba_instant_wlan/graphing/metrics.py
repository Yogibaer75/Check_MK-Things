#!/usr/bin/env python3
'''Metric definition for PSUs'''
# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

from cmk.graphing.v1 import Title, graphs, metrics

metric_channel_utilization_0 = metrics.Metric(
    name="channel_utilization_0",
    title=Title("Channel Utilization 0"),
    unit=metrics.Unit(metrics.DecimalNotation("Percent")),
    color=metrics.Color.BROWN,
)

metric_channel_utilization_1 = metrics.Metric(
    name="channel_utilization_1",
    title=Title("Channel Utilization 1"),
    unit=metrics.Unit(metrics.DecimalNotation("Percent")),
    color=metrics.Color.LIGHT_BROWN,
)

metric_noise_floor_0 = metrics.Metric(
    name="noise_floor_0",
    title=Title("Noise Floor 0"),
    unit=metrics.Unit(metrics.DecimalNotation("dBm")),
    color=metrics.Color.GREEN,
)

metric_noise_floor_1 = metrics.Metric(
    name="noise_floor_1",
    title=Title("Noise Floor 1"),
    unit=metrics.Unit(metrics.DecimalNotation("dBm")),
    color=metrics.Color.DARK_GREEN,
)

metric_transmit_power_0 = metrics.Metric(
    name="transmit_power_0",
    title=Title("Transmit Power 0"),
    unit=metrics.Unit(metrics.DecimalNotation("dBm")),
    color=metrics.Color.BLUE,
)

metric_transmit_power_1 = metrics.Metric(
    name="transmit_power_1",
    title=Title("Transmit Power 1"),
    unit=metrics.Unit(metrics.DecimalNotation("dBm")),
    color=metrics.Color.DARK_BLUE,
)

metric_clients = metrics.Metric(
    name="clients",
    title=Title("Connected Clients"),
    unit=metrics.Unit(metrics.DecimalNotation("Count")),
    color=metrics.Color.CYAN,
)

metric_perc = metrics.Metric(
    name="perc",
    title=Title("Memory Usage"),
    unit=metrics.Unit(metrics.DecimalNotation("Percent")),
    color=metrics.Color.PURPLE,
)

graph_transmit_power = graphs.Graph(
    name="aruba_instant_wlan_transmit_power",
    title=Title("Transmit Power"),
    simple_lines=[
        "transmit_power_0",
        "transmit_power_1",
    ],
)

graph_noise_floor = graphs.Graph(
    name="aruba_instant_wlan_noise_floor",
    title=Title("Noise Floor"),
    simple_lines=[
        "noise_floor_0",
        "noise_floor_1",
    ],
)

graph_channel_utilization = graphs.Graph(
    name="aruba_instant_wlan_channel_utilization",
    title=Title("Channel Utilization"),
    simple_lines=[
        "channel_utilization_0",
        "channel_utilization_1",
    ],
)
