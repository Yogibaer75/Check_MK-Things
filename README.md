# Checkmk Plugins

Checkmk extensions by Andreas Doehler. Each Checkmk version has its own branch, this one is for **Checkmk 2.5** (`cmk2.5`).

Every directory contains one plugin: the source files, the built MKP, its manifest and a readme.

| Plugin | Description | Site path |
|---|---|---|
| [arcserve_backup2](arcserve_backup2/) | Classic Arcserve Backup status | `cmk_addons/plugins` |
| [arcserve_udp](arcserve_udp/) | Arcserve UDP job and host status | `cmk_addons/plugins` |
| [hyperv_cluster](hyperv_cluster/) | Hyper-V cluster and VM checks | `cmk/plugins` |
| [prism_v4](prism_v4/) | Nutanix Prism checks for API v4 | `cmk/plugins` |

Plugins below `cmk/plugins` share the namespace of the plugins shipped with Checkmk and can override them.

## Installation

Download the MKP from the plugin directory and install it in the site:

```bash
mkp add <plugin>-<version>.mkp
mkp enable <plugin> <version>
```
