#!/usr/bin/env bash
# apks.txt'teki APK'ları repo/ klasörüne indirir ve SHA-256 özetlerini doğrular.
set -euo pipefail
cd "$(dirname "$0")/.."

while read -r sha file url; do
  [[ -z "$sha" || "$sha" == \#* ]] && continue
  out="repo/$file"
  if [[ -f "$out" ]] && echo "$sha  $out" | sha256sum --check --status; then
    continue
  fi
  echo "indiriliyor: $file"
  curl -fsSL --retry 5 --retry-all-errors --retry-delay 5 -o "$out.part" "$url"
  echo "$sha  $out.part" | sha256sum --check --quiet
  mv "$out.part" "$out"
done < apks.txt
