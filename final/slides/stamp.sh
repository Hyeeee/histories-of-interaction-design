#!/bin/sh
# Stamp a new version before each push: the deck compares it with version.txt and reloads past stale caches.
cd "$(dirname "$0")"
V=$(date +%Y%m%d%H%M%S)
printf '%s\n' "$V" > version.txt
sed -i -E "s/const DECK_V = '[0-9]*';/const DECK_V = '$V';/; s/([?;]v=)[0-9]+/\1$V/g" index.html
echo "$V"
