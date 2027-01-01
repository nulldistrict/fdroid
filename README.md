# nulldistrict F-Droid

**English** · [Türkçe](#türkçe)

F-Droid repository for my Android apps: <https://nulldistrict.github.io/fdroid/>

Add this address under **Settings → Repositories** in F-Droid:

```
https://nulldistrict.github.io/fdroid/repo?fingerprint=5EF8C9E33E02B2F073CDAC301F06E36EA68A2A5FF1EF22D94F0463C7135FD7E5
```

| App | Description |
|---|---|
| [Sun Day](https://github.com/nulldistrict/sunday-android) | UV index tracking and vitamin D estimates |
| [Boşluk](https://codeberg.org/erenkaplan/bosluk) | Free space wiper |
| [Burrow](https://codeberg.org/erenkaplan/burrow) | Private XMPP chat |
| [Signal EK](https://github.com/nulldistrict/Signal-Android) | Unofficial Signal fork |

## Adding a release

1. Add the APK's SHA-256, file name (`package_versioncode.apk`) and download address to `apks.txt`.
2. In `metadata/<package>.yml`, add the version under `Builds` and update `CurrentVersion` and `CurrentVersionCode`.
3. Write the release notes in `metadata/<package>/{tr,en-US}/changelogs/<versioncode>.txt`.
4. Run `scripts/update.sh` (needs the Android SDK, Java and uv), then commit and push.

A new app also needs `metadata/<package>.yml`, `name.txt`, `summary.txt` and `description.txt` in both languages, and `icon.png` under `en-US`.

## Türkçe

Android uygulamalarım için F-Droid deposu: <https://nulldistrict.github.io/fdroid/tr.html>

F-Droid'de **Ayarlar → Depolar** altına şu adresi ekleyin:

```
https://nulldistrict.github.io/fdroid/repo?fingerprint=5EF8C9E33E02B2F073CDAC301F06E36EA68A2A5FF1EF22D94F0463C7135FD7E5
```

| Uygulama | Açıklama |
|---|---|
| [Sun Day](https://github.com/nulldistrict/sunday-android) | UV indeksi takibi ve D vitamini tahmini |
| [Boşluk](https://codeberg.org/erenkaplan/bosluk) | Boş alanın üzerine yazar |
| [Burrow](https://codeberg.org/erenkaplan/burrow) | Gizlilik odaklı XMPP sohbeti |
| [Signal EK](https://github.com/nulldistrict/Signal-Android) | Resmî olmayan Signal fork'u |

### Yeni sürüm ekleme

1. `apks.txt` dosyasına APK'nın SHA-256 özetini, dosya adını (`paketadı_sürümkodu.apk`) ve indirme adresini ekleyin.
2. `metadata/<paketadı>.yml` dosyasında `Builds` altına sürümü ekleyin, `CurrentVersion` ve `CurrentVersionCode` değerlerini güncelleyin.
3. Sürüm notlarını `metadata/<paketadı>/{tr,en-US}/changelogs/<sürümkodu>.txt` dosyalarına yazın.
4. `scripts/update.sh` çalıştırın (Android SDK, Java ve uv gerekir), değişiklikleri commit'leyip gönderin.

Yeni bir uygulama için ayrıca `metadata/<paketadı>.yml` ile her iki dilde `name.txt`, `summary.txt` ve `description.txt`, `en-US` altında da `icon.png` gerekir.
