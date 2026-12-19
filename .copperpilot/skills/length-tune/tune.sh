#!/usr/bin/env bash
# Length tuning helper for this workspace (installed by rea-hardware). See SKILL.md.
exec /tmp/rea/venv/bin/python3 -m rea_hardware tune "$@"
