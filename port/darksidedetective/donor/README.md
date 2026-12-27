# Donor APKs (not included)

The first-launch setup takes Unity's Android player from two donor APKs. They hold Unity Technologies' own files, which
may not be redistributed, so you build them once from Unity's official download:

1. Download **Android Build Support** for Unity **2019.4.18f1** from
   [Unity's release page](https://unity.com/releases/editor/whats-new/2019.4.18).
2. Unpack the installer with [7-Zip](https://www.7-zip.org/) into an empty folder. You don't need to install Unity.
3. Run on a PC with Python 3:

   ```sh
   python darksidedetective/tools/build_donors.py <that folder>
   ```

It writes `donor-2019.4.18f1-il2cpp-arm64.apk` and `donor-2019.4.18f1-mono-armv7.apk` into this folder. Every file is
checked by SHA-256 against the ones this port was tested with. Do not publish the two APKs.
