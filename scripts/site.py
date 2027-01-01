#!/usr/bin/env python3
"""index.html (İngilizce) ve tr.html (Türkçe) sayfalarını imzalı listeden üretir."""
import json
import pathlib
import re
from html import escape

root = pathlib.Path(__file__).resolve().parent.parent
index = json.loads((root / "repo/index-v2.json").read_text())
fingerprint = re.search(r"fingerprint=([0-9A-F]{64})", (root / "README.md").read_text())[1]
address = f"{index['repo']['address']}?fingerprint={fingerprint}"

TEXT = {
    "tr": {
        "file": "tr.html", "other": '<a href="./" lang="en">English</a>',
        "source": "kaynak kodu", "add": "Depoyu ekle",
        "how": f'F-Droid yüklü telefonda <a href="https://fdroid.link/#{address}">bu bağlantıyı aç</a>, '
               "QR kodunu okut ya da adresi Ayarlar → Depolar altına yapıştır.",
        "qr": "Depo adresinin QR kodu",
    },
    "en-US": {
        "file": "index.html", "other": '<a href="tr.html" lang="tr">Türkçe</a>',
        "source": "source", "add": "Add the repo",
        "how": f'On a phone with F-Droid, <a href="https://fdroid.link/#{address}">open this link</a>, '
               "scan the QR code, or paste the address under Settings → Repositories.",
        "qr": "QR code of the repo address",
    },
}


def app_html(data, locale, text):
    meta = data["metadata"]
    # En yeni kararlı sürüm başta gelir; çok mimarili sürümlerde bu arm64'tür.
    version = next(v for v in data["versions"].values() if not v.get("releaseChannels"))
    name = re.sub(r" \(.*\)$", "", meta["name"][locale])
    size = f"{version['file']['size'] / 1e6:.0f} MB"
    number = version["manifest"]["versionName"].split("+")[0]
    summary = escape(meta["summary"][locale]) + "."
    return f"""<article class="app">
<img src="repo{meta['icon']['en-US']['name']}" width="72" height="72" alt="">
<div>
<div class="top"><h2>{escape(name)}</h2><span class="meta">{escape(number)} · {size}</span></div>
<p>{summary}</p>
<div class="links"><a href="{meta['sourceCode']}">{text['source']}</a><a href="repo{version['file']['name']}">apk</a></div>
</div>
</article>"""


for locale, text in TEXT.items():
    apps = sorted(index["packages"].items(), key=lambda a: a[1]["metadata"]["name"][locale].lower())
    body = "\n".join(app_html(data, locale, text) for _, data in apps)
    (root / text["file"]).write_text(f"""<!DOCTYPE html>
<html lang="{locale}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>空值街区 / f-droid</title>
<link rel="icon" href="/favicon.ico">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
<h1><a class="site" href="/">空值街区</a> / f-droid</h1>
<nav><a href="#repo">{text['add']}</a>{text['other']}<a href="https://github.com/nulldistrict/fdroid">Github</a></nav>
</header>
<main>
{body}
<section class="add" id="repo">
<h2>{text['add']}</h2>
<p>{text['how']}</p>
<pre>{address}</pre>
<img class="qr" src="repo/index.png" width="148" height="148" alt="{text['qr']}">
</section>
</main>
</body>
</html>
""")
