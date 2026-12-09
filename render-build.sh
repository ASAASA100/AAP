#!/usr/bin/env bash
# Render build step: restore binary images stored as base64 (pushed via API) into the published folder.
set -euo pipefail
base64 -d binary/favicon.png.b64 > public/favicon.png
base64 -d binary/aap-mark.webp.b64 > public/assets/aap-mark.webp
base64 -d binary/og-image.jpg.b64 > public/assets/og-image.jpg
echo "AAP site v1.0 assets restored"
