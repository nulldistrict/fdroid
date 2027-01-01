#!/usr/bin/env python3
"""İmzalı liste ile apks.txt ve repo/ içeriğinin birebir uyuştuğunu denetler."""
import hashlib
import json
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent.parent
rows = [l.split() for l in (root / "apks.txt").read_text().splitlines()
        if l.strip() and not l.startswith("#")]
wanted = {name: sha for sha, name, _ in rows}

index = json.loads((root / "repo/index-v2.json").read_text())
listed, errors = {}, []
for app, data in index["packages"].items():
    for field in ("name", "summary", "description"):
        missing = {"en-US", "tr"} - set(data["metadata"].get(field, {}))
        if missing:
            errors.append(f"{app}: {field} eksik: {sorted(missing)}")
    if not data["metadata"].get("icon"):
        errors.append(f"{app}: simge eksik")
    for version in data["versions"].values():
        missing = {"en-US", "tr"} - set(version.get("whatsNew", {}))
        if missing:
            code = version["manifest"]["versionCode"]
            errors.append(f"{app} {code}: sürüm notu eksik: {sorted(missing)}")
        listed[version["file"]["name"].lstrip("/")] = version["file"]["sha256"]

if listed != wanted:
    errors.append(f"liste ile apks.txt farklı: {sorted(set(listed.items()) ^ set(wanted.items()))}")
entry = json.loads((root / "repo/entry.json").read_text())
if hashlib.sha256((root / "repo/index-v2.json").read_bytes()).hexdigest() != entry["index"]["sha256"]:
    errors.append("entry.json, index-v2.json ile uyuşmuyor")
for name, sha in wanted.items():
    path = root / "repo" / name
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
        errors.append(f"APK eksik ya da bozuk: {name}")

if errors:
    sys.exit("\n".join(errors))
print(f"Tamam: {len(index['packages'])} uygulama, {len(listed)} APK")
