# Checkmk Plugins

Checkmk extensions by Andreas Doehler. Each Checkmk version has its own branch, this one is for **Checkmk 3.0** (`cmk3.0`).

Every directory contains one plugin: the source files, the built MKP, its manifest and a readme.

| Plugin | Description | Site path |
|---|---|---|
| [arcserve_backup2](arcserve_backup2/) | Classic Arcserve Backup status | `cmk_addons/plugins` |
| [arcserve_udp](arcserve_udp/) | Arcserve UDP job and host status | `cmk_addons/plugins` |
| [aruba_cx_sensors](aruba_cx_sensors/) | Aruba CX 6k Sensor Status | `cmk_addons/plugins` |
| [aruba_instant_wlan](aruba_instant_wlan/) | Aruba Instant WLAN Checks | `cmk_addons/plugins` |
| [bacs_battery](bacs_battery/) | BACS Battery Checks | `cmk_addons/plugins` |
| [cppm](cppm/) | CPPM Checks | `cmk_addons/plugins` |
| [dell_powervault_me4](dell_powervault_me4/) | Dell/EMC Powervault ME4 Storage Checks | `cmk_addons/plugins` |
| [environmux_minilx](environmux_minilx/) | Environmux MiniLX | `cmk_addons/plugins` |
| [extreme_hipath_wlc](extreme_hipath_wlc/) | Extreme HiPath WLC APs and Clients | `cmk_addons/plugins` |
| [extreme_vsp_sensors](extreme_vsp_sensors/) | Extreme Networks VSP | `cmk_addons/plugins` |
| [fail2ban](fail2ban/) | Fail2Ban Plugin | `cmk_addons/plugins` |
| [fortigate_update](fortigate_update/) | Fortigate Update | `cmk_addons/plugins` |
| [huawei_dorado](huawei_dorado/) | Huawei Dorado Storage Checks | `cmk_addons/plugins` |
| [huawei_wlc](huawei_wlc/) | Huawei WLC Check | `cmk_addons/plugins` |
| [hyperv_cluster](hyperv_cluster/) | Hyper-V cluster and VM checks | `cmk/plugins` |
| [macmon](macmon/) | MacMon Checks | `cmk_addons/plugins` |
| [netbackup_jobs](netbackup_jobs/) | Netbackup Jobs | `cmk_addons/plugins` |
| [npt](npt/) | NPT Special Agent und Checks | `cmk_addons/plugins` |
| [oracle_ilom](oracle_ilom/) | Oracle ILOM Checks | `cmk_addons/plugins` |
| [prism_v4](prism_v4/) | Nutanix Prism checks for API v4 | `cmk/plugins` |
| [sophosxg](sophosxg/) | SophosXG | `cmk_addons/plugins` |
| [threepar_ssh](threepar_ssh/) | HPE 3par SSH special agent | `cmk_addons/plugins` |
| [win_firewall_status](win_firewall_status/) | Windows Firewall Status | `cmk_addons/plugins` |
| [windows_dedup](windows_dedup/) | Windows Volume Deduplication Status | `cmk_addons/plugins` |
| [windows_patch_day](windows_patch_day/) | Windows Patch Day | `cmk_addons/plugins` |

Plugins below `cmk/plugins` share the namespace of the plugins shipped with Checkmk and can override them.
The directories `prism` and `prism_phase2` are no plugins of their own. They belong to `prism_v4` and hide the Prism plugins shipped with Checkmk.

## Installation

Download the MKP from the plugin directory and install it in the site:

```bash
mkp add <plugin>-<version>.mkp
mkp enable <plugin> <version>
```
