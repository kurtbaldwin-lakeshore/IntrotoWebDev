#!/bin/sh
# Usage: ./reset.sh LP7/DT7_2_Class_ID_Selectors_Specificity
set -e
D="$1"
if [ -z "$D" ] || [ ! -d "$D/starter" ]; then echo "Give a DT folder that contains starter/"; exit 1; fi
rm -rf "$D/demonstrate"
cp -R "$D/starter" "$D/demonstrate"
echo "Reset $D/demonstrate from starter"
