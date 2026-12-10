#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 GROTAXE
set -euo pipefail

ROOT=$(dirname "$(realpath -- "${BASH_SOURCE[0]}")")

exec python3 "$ROOT/scripts/manage-install.py" uninstall "$@"
