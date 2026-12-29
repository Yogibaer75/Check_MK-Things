# Fail2ban Check

Changelog:

- 2.2.0 - plugin runs with CMK 2.3 but with old API
- 2.3.0 - migrated to CMK 2.3 API
- 2.3.1 - fixed import error
- 2.4.0 - agent plugin moved to the CMK 2.5 layout, agent rule and bakery plugin added

The agent plugin is deployed with the agent rule "Fail2ban jails (Linux)". Without the agent bakery,
download it from the Linux agent page in the setup and copy it to `/usr/lib/check_mk_agent/plugins/`.
