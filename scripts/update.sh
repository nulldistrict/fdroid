#!/usr/bin/env bash
# APK'ları indirir, depo listesini üretir ve yerel anahtarla imzalar.
# Anahtar ve parola yalnızca bu bilgisayarda durur, GitHub'a gönderilmez.
set -euo pipefail
cd "$(dirname "$0")/.."

: "${ANDROID_HOME:=$HOME/Android/Sdk}"
: "${FDROID_KEYSTORE:=$HOME/keys/fdroid-repo.p12}"
: "${FDROID_KEYSTORE_PASS_FILE:=$HOME/keys/fdroid-repo.pass}"
FDROID_KEYSTORE_PASS="${FDROID_KEYSTORE_PASS:-$(cat "$FDROID_KEYSTORE_PASS_FILE")}"
export ANDROID_HOME FDROID_KEYSTORE FDROID_KEYSTORE_PASS

scripts/fetch-apks.sh
uvx --python 3.13 --from fdroidserver==2.4.6 fdroid update "$@"
python3 scripts/check.py
python3 scripts/site.py
