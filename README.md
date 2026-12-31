# Checkmk Plugins

Checkmk extensions by Andreas Doehler. This branch is for **Checkmk 2.3 and 2.4** (`cmk2.3`). Plugins for Checkmk 2.5 are in branch `cmk2.5`.

Every directory contains one plugin: the source files, the built MKP, its manifest and mostly a readme.

| Plugin | Description | Version | Requires | Usable until (excl.) |
|---|---|---|---|---|
| [arcserve_backup2](arcserve_backup2/) | Classic Arcserve Backup Status | 1.1.5 | 2.3.0b1 | - |
| [arcserve_udp](arcserve_udp/) | Arcserve UDP Job and Host status | 2.2.7 | 2.3.0b1 | 2.5.0b1 |
| [aruba_cx_sensors](aruba_cx_sensors/) | Aruba CX 6k Sensor Status | 2.4.5 | 2.4.0b1 | - |
| [aruba_instant_wlan](aruba_instant_wlan/) | Aruba Instant WLAN Checks | 1.3.5 | 2.3.0b1 | 3.1.0b1 |
| [bacs_battery](bacs_battery/) | BACS Battery Checks | 2.3.2 | 2.3.0b1 | - |
| [cppm](cppm/) | CPPM Checks | 1.1.0 | 2.3.0b1 | - |
| [dell_powervault_me4](dell_powervault_me4/) | Dell/EMC Powervault ME4 Storage Checks | 3.4.3 | 2.3.0b1 | - |
| [environmux_minilx](environmux_minilx/) | Environmux MiniLX | 1.0.2 | 2.3.0p33 | - |
| [extreme_hipath_wlc](extreme_hipath_wlc/) | Extreme HiPath WLC APs and Clients | 2.4.5 | 2.3.0b1 | - |
| [extreme_vsp_sensors](extreme_vsp_sensors/) | Extreme Networks VSP | 1.2.1 | 2.3.0b1 | - |
| [fail2ban](fail2ban/) | Fail2Ban Plugin | 2.3.1 | 2.3.0b1 | - |
| [fortigate_update](fortigate_update/) | Fortigate Update | 2.4.2 | 2.3.0b1 | - |
| [huawei_dorado](huawei_dorado/) | Huawei Dorado Storage Checks | 1.1.2 | 2.3.0b1 | - |
| [huawei_wlc](huawei_wlc/) | Huawei WLC Check | 1.1.0 | 2.3.0b1 | - |
| [hyperv](hyperv/) | Hyper-V Cluster Checks | 3.3.19 | 2.3.0b1 | 2.5.0b1 |
| [macmon](macmon/) | MacMon Checks | 2.1.1 | 2.3.0b1 | 2.5.0b1 |
| [netbackup_jobs](netbackup_jobs/) | Netbackup Jobs | 1.0.1 | 2.4.0b1 | - |
| [npt](npt/) | NPT Special Agent und Checks | 2.1.3 | 2.4.0p19 | - |
| [nutanix](nutanix/) | Fix for Prism special agent | 1.0.1 | 2.3.0p5 | 2.3.0p99 |
| [oracle_ilom](oracle_ilom/) | Oracle ILOM Checks | 2.4.0 | 2.3.0b1 | - |
| [redfish](redfish/) | Redfish Restful API Checks | 2.3.79 | 2.3.0b6 | 2.4.0b1 |
| [redfish_extensions](redfish_extensions/) | Redfish Extensions | 1.3.10 | 2.4.0b1 | 2.5.0b1 |
| [sophosxg](sophosxg/) | SophosXG | 2.4.2 | 2.3.0b1 | - |
| [threepar_ssh](threepar_ssh/) | HPE 3par SSH special agent | 2.3.3 | 2.3.0p1 | 2.4.0b1 |
| [win_firewall_status](win_firewall_status/) | Windows Firewall Status | 2.4.8 | 2.3.0b1 | 2.5.0b1 |
| [windows_dedup](windows_dedup/) | Windows Volume Deduplication Status | 1.3.2 | 2.3.0b1 | - |
| [windows_patch_day](windows_patch_day/) | Windows Patch Day | 2.3.12 | 2.3.0b1 | 2.5.0b1 |

## Installation

Download the MKP from the plugin directory and install it in the site:

```bash
mkp add <plugin>-<version>.mkp
mkp enable <plugin> <version>
```
