#!/usr/bin/env python3
'''macmon special agent'''
# -*- encoding: utf-8; py-indent-offset: 4 -*-

# (c) Andreas Doehler <andreas.doehler@bechtle.com/andreas.doehler@gmail.com>

# License: GNU General Public License v2

import argparse
import csv
import sys
from collections.abc import Sequence

import requests
import urllib3

from cmk.password_store.v1_unstable import (
    PasswordStoreError,
    parser_add_secret_option,
    resolve_secret_option,
)

PASSWORD_OPTION = "password"
COLUMNS = ("MAC", "Last seen (IF)", "Network device", "IfIndex")


class MacmonError(Exception):
    """macmon did not deliver the expected data"""


def parse_arguments(argv: Sequence[str] | None) -> argparse.Namespace:
    """argument parser"""
    parser = argparse.ArgumentParser(prog="agent_macmon", description=__doc__)
    parser.add_argument(
        "--debug", action="store_true", help="Let Python exceptions come through"
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=10,
        help="Timeout in seconds for connect",
    )
    parser.add_argument(
        "--server",
        type=str,
        required=True,
        metavar="ADDRESS",
        help="host to connect to",
    )
    parser.add_argument("--port", type=int, metavar="PORT", default=443)
    parser.add_argument(
        "--username", type=str, required=True, metavar="USER", help="user account"
    )
    parser_add_secret_option(
        parser,
        long=f"--{PASSWORD_OPTION}",
        help="password for that account",
        required=True,
    )
    return parser.parse_args(argv)


def fetch_report(args: argparse.Namespace, report: str) -> str:
    """get one report as csv"""
    # The certificate is not verified, same as in the older versions
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    response = requests.get(
        f"https://{args.server}:{args.port}/api/v1.1/reports/{report}/",
        params={"format": "csv"},
        auth=(
            args.username.encode("utf-8"),
            resolve_secret_option(args, PASSWORD_OPTION).reveal().encode("utf-8"),
        ),
        timeout=args.timeout,
        verify=False,
    )
    response.raise_for_status()
    return response.content.decode("utf-8")


def parse_devices(csvdata: str) -> list[dict[str, str]]:
    """one entry per MAC, the first one wins"""
    reader = csv.DictReader(csvdata.splitlines(), delimiter=";")
    if reader.fieldnames and "MAC" not in reader.fieldnames:
        raise MacmonError("unexpected answer, the report has no column 'MAC'")
    devices: dict[str, dict[str, str]] = {}
    for row in reader:
        devices.setdefault(row["MAC"], row)
    return list(devices.values())


def main() -> int:
    """special agent main"""
    args = parse_arguments(None)
    try:
        devices = parse_devices(fetch_report(args, "unauthorisedMacs"))
    except (requests.RequestException, PasswordStoreError, MacmonError, ValueError) as exc:
        if args.debug:
            raise
        sys.stderr.write(f"ERROR: {exc}\n")
        return 1

    print("<<<macmon_unauth:sep(124)>>>")
    for device in devices:
        print("|".join(str(device.get(column)) for column in COLUMNS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
