# Migrated Prism API v1/v2 checks to API v4

**Note:** From version 1.2.0 on (Checkmk 3.0 only) this package hides the Prism plugins shipped with Checkmk (`prism` and `prism_phase2`) as long as it is enabled. Hosts still using the built-in Nutanix Prism special agent rule get no data from it, please switch them to the v4 rule of this package. After disabling the package the built-in plugins are available again.

Categories from sebastian.haeger@sva.de

- 1.1.2 - added v4 special agent
- 1.1.3 - prism v4 checks
- 1.1.4 - added rules for special agent
- 1.1.5 - some more fixes
- 1.1.6 - added categories check and rule
- 1.1.7 - make mypy happy
- 1.1.8 - little bit more cleanup
- 1.1.9 - repackaged as only v4 checks
- 1.1.10 - typo fixed
- 1.1.11 - modified ruleset for vm state
- 1.1.12 - single VM state check with ignored added
- 1.1.13 - extension with some new checks / HW/SW inventory / more performance data
- 1.1.15 - logwatch feature for special agent - from sebastian.haeger@sva.de
- 1.1.16 - semi automatic API version detection
- 1.1.17 - host network - link speed can be configured with interface rule
- 1.2.0 - Hide the Prism plugins shipped with Checkmk, add missing rulesets
