#!/bin/bash
set -euo pipefail
python3 packaging/bundle.py
convert packaging/icon.png -define icon:auto-resize=256,128,64,48,32,16 build/icon.ico
makensis packaging/windows/setup.nsi
