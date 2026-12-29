# HPE 3PAR SSH Agent

HPE 3par agent what uses SSH to retrieve different informations from the storage.
This information is not available via WebAPI

Changelog:

- 1.0.0 - first ported version from old pre 1.6 checks and agents
- 1.0.1 - bug in agent output decoding solved
- 2.3.0 - fully converted to CMK 2.3 API
- 2.3.1 - moved to new path
- 2.3.2 - fix for wrong import path after change of plugin location
- 2.3.3 - fixed parse function for some checks
- 2.3.4 - usable with CMK 2.4 and 2.5
