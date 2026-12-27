#!/usr/bin/env python3
"""Make the two donor APKs from Unity's own Android Support 2019.4.18f1. Run on a PC with Python 3:

    python build_donors.py <folder with the unpacked installer>

1. Download "Android Build Support" for Unity 2019.4.18f1 from Unity:
   https://unity.com/releases/editor/whats-new/2019.4.18
2. Unpack the installer with 7-Zip into an empty folder (or point this script at an installed editor's
   Editor/Data/PlaybackEngines/AndroidPlayer folder).
3. Run this script on that folder.

Every file is found by its size and SHA-256, so the result is exactly what this port was tested with.
"""
import hashlib, json, sys, zipfile
from pathlib import Path

DONORS = json.loads(r'''{
 "donor-2019.4.18f1-il2cpp-arm64.apk": [
  ["lib/arm64-v8a/libmain.so", 6424, "5c6fea5ba7703c77d79858f53ad8acb59c0ffe3a42509c3ceaa7a59c270db243"],
  ["lib/arm64-v8a/libunity.so", 23104088, "afe71242cb05228468ed708369369588a245ad81a121f7ee9d9eef0a0d73b327"],
  ["lib/arm64-v8a/libil2cpp.so", 0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],
  ["assets/bin/Data/unity default resources", 3705092, "7957d9b8ca877399b2c404124e428e21dff145b0f0af2962cda45fa7e7a7d8a1"]
 ],
 "donor-2019.4.18f1-mono-armv7.apk": [
  ["assets/bin/Data/Managed/UnityEngine.AIModule.dll", 44032, "280e0f8917fd2ec7545a9bbf1f121bcb6dbc5d6befa7d90a78c83cd0a2a55447"],
  ["assets/bin/Data/Managed/UnityEngine.ARModule.dll", 12800, "367968b4724f7b95238af1c299bb1526e749a79f86630fe7a6e615dcbc2441ae"],
  ["assets/bin/Data/Managed/UnityEngine.AccessibilityModule.dll", 12288, "e317faa9f2f1e861d0eb68874fce56a03047a901c77c9f1d2620bd484baa5897"],
  ["assets/bin/Data/Managed/UnityEngine.AndroidJNIModule.dll", 56832, "35cec7b4dd5c253a6b49ca26c694a319a640261dd5b9652f7dd7356962f127c4"],
  ["assets/bin/Data/Managed/UnityEngine.AnimationModule.dll", 145408, "7330727fb7c9389cb20c78cd260e82277865f51ca4065ca42c9e5acc4255a632"],
  ["assets/bin/Data/Managed/UnityEngine.AssetBundleModule.dll", 20992, "0755261f9194ba0d65d1ccef5dc07dc7e81d7f9a872707d102e170c9bc753f4f"],
  ["assets/bin/Data/Managed/UnityEngine.AudioModule.dll", 56832, "342a960e4474386d4fa5ac6431f08c8134b68ec32d9e69b1d5590a45cfde1104"],
  ["assets/bin/Data/Managed/UnityEngine.ClothModule.dll", 15360, "0c616a91af24fe44e76cae87908b912cead50155fcb2c0687648ca8ca43ce12c"],
  ["assets/bin/Data/Managed/UnityEngine.CoreModule.dll", 982528, "3881cc4c337dbf1eeb5b6ede5023e3c2b45a74a69986086bd22c08f3616dcc61"],
  ["assets/bin/Data/Managed/UnityEngine.CrashReportingModule.dll", 9216, "592eaac34d8d6eedc2536b2e42ff34b17a748cb468ca1cb533bdad41da69c51b"],
  ["assets/bin/Data/Managed/UnityEngine.DSPGraphModule.dll", 17920, "86d64e634acff51fdbe3f3acbc287899aff617f0bba6494c699edfdd9d526923"],
  ["assets/bin/Data/Managed/UnityEngine.DirectorModule.dll", 13312, "b4747a594436084cceb624aac355dac94a76719e9c2325a5e8e4ec3d4a28229e"],
  ["assets/bin/Data/Managed/UnityEngine.GameCenterModule.dll", 27136, "672bfb9f2bdaf313b45c1d0f90bcd9a28ef01f74362464fd9d4f8f61cc662848"],
  ["assets/bin/Data/Managed/UnityEngine.GridModule.dll", 13824, "0b00b7df658ee40b2de13cd9d01fdb3fdadcfa3f1bc681e2b0904cdadba62cba"],
  ["assets/bin/Data/Managed/UnityEngine.HotReloadModule.dll", 8704, "1ca0805b3b5fa4a4b6b5e21ca06aef305b2fb180117e92ce3a13bcf8d78d8bec"],
  ["assets/bin/Data/Managed/UnityEngine.IMGUIModule.dll", 156160, "e81270680dd280eba98636ded5a11d025f31b0e4b00b2ca86ff31882e4a116a1"],
  ["assets/bin/Data/Managed/UnityEngine.ImageConversionModule.dll", 12800, "1b8ea945a076503c8be489468270454675c2467b88f65bcddd6a28c19df6b826"],
  ["assets/bin/Data/Managed/UnityEngine.InputLegacyModule.dll", 26112, "50ca47c32c466cd25e126104543bc8f57d00396035758994d190106fa39f3282"],
  ["assets/bin/Data/Managed/UnityEngine.InputModule.dll", 11776, "8830677835a1014271b18646556b7107011fb7bbed1f00579f2b44af5877b25d"],
  ["assets/bin/Data/Managed/UnityEngine.JSONSerializeModule.dll", 10752, "9df8dbe36e0a348b7519cc79f6cd68d4c66ad032c283e254ff4b3a1657297939"],
  ["assets/bin/Data/Managed/UnityEngine.LocalizationModule.dll", 9728, "4fedba2437c329b466132c99ab71c3c026d144066732f917a96b5dd9c3d982e6"],
  ["assets/bin/Data/Managed/UnityEngine.ParticleSystemModule.dll", 134656, "d5497d76c8fd5b518d9407e678de76e0092d73c81748bb5470598eaee9117eb5"],
  ["assets/bin/Data/Managed/UnityEngine.PerformanceReportingModule.dll", 9216, "34a7ca0ac75a34f14bb9135e2647d9f9c3fccaea1341bb8979e95c6f2d27dbf3"],
  ["assets/bin/Data/Managed/UnityEngine.Physics2DModule.dll", 105472, "5954bd901ba1ecbab6e806a5e1436fabbce5146540f78d487b88de86d9c87045"],
  ["assets/bin/Data/Managed/UnityEngine.PhysicsModule.dll", 87040, "83c801d442d618e28c68f8343f457c9729d6523709f1f260d135a84a63c0e58c"],
  ["assets/bin/Data/Managed/UnityEngine.ProfilerModule.dll", 8704, "3734ed4328487f598518661ade86ed031345fa9710b4791a4352f7dc4d2ef404"],
  ["assets/bin/Data/Managed/UnityEngine.ScreenCaptureModule.dll", 9728, "faeed1301c019065f6571a22a04da22c23c5abcf733fb6d61d98ddc5fdfe4962"],
  ["assets/bin/Data/Managed/UnityEngine.SharedInternalsModule.dll", 19456, "750b66db04e9e296190436c9bb254788b48e4d4e512ec018ceadb840d2cafaf2"],
  ["assets/bin/Data/Managed/UnityEngine.SpriteMaskModule.dll", 10240, "90244473bf85bf2dc0a2dfad20a64c28affcbb6cf7f1e76c4c7091bf21fff229"],
  ["assets/bin/Data/Managed/UnityEngine.SpriteShapeModule.dll", 13824, "a47535c738aca590196df9322210abe6f938081dc61cc3d149cea957764de8ca"],
  ["assets/bin/Data/Managed/UnityEngine.StreamingModule.dll", 9216, "026b8900627416d5c3cdad46a3ef8419879a5dd4cf5cf8930ce8b661668a4be1"],
  ["assets/bin/Data/Managed/UnityEngine.SubstanceModule.dll", 13312, "8f2d81084498edf91d2e1930fffa2027cacd0900f40bb0dfabb50de794bc5fa9"],
  ["assets/bin/Data/Managed/UnityEngine.SubsystemsModule.dll", 16896, "1bb13ae7a7cfb75ae9cb26e4a41f5e2f778ce963f75f79cac89417bc166a0747"],
  ["assets/bin/Data/Managed/UnityEngine.TLSModule.dll", 8704, "23b0df12c5be49e6987e75649683e2f1ad14c1bb1130bb085b6fd1d7daab2f8a"],
  ["assets/bin/Data/Managed/UnityEngine.TerrainModule.dll", 80384, "b43a2fa2cb5a0711519494102bba3928996771da07a371d146d168c592d49b35"],
  ["assets/bin/Data/Managed/UnityEngine.TerrainPhysicsModule.dll", 9728, "fa5720fd4bf6d6639ee749fb4f476394225bc5778b65ed73c2d3a6c5f25f3ae8"],
  ["assets/bin/Data/Managed/UnityEngine.TextCoreModule.dll", 183808, "d62331a850445beb794b7acd5511dade68053ef83fab645c38f9dedc072ffe3c"],
  ["assets/bin/Data/Managed/UnityEngine.TextRenderingModule.dll", 27648, "514f435a426c411410ad783bf989925d15c180ab68bdd92f3fe87c3783e5f242"],
  ["assets/bin/Data/Managed/UnityEngine.TilemapModule.dll", 25088, "736cdc72eedc6c8ebca52da37d8feff0227a0af572037c41d2052f8a19312c23"],
  ["assets/bin/Data/Managed/UnityEngine.UIElementsModule.dll", 725504, "16ab7240301fd145df497c1f82753f17cdbb98162b204bdf8f329b5bd8722015"],
  ["assets/bin/Data/Managed/UnityEngine.UIModule.dll", 23040, "09e9dd873e596c573d031e6419e456db87b3090024ce89c441b4b335e99117aa"],
  ["assets/bin/Data/Managed/UnityEngine.UNETModule.dll", 77312, "626db33a01c28c8b74351296c9476d12378672d19ee4aa72d99921252e90b3cf"],
  ["assets/bin/Data/Managed/UnityEngine.UmbraModule.dll", 8704, "b80f10b27391a80e36c45bbb6f6ca00a035d939bf79629ea5181f9ddfd86eb10"],
  ["assets/bin/Data/Managed/UnityEngine.UnityAnalyticsModule.dll", 32768, "1a6804f18a913b7275f8161f3d7c73629fa0997c225f1ea56f083a6755acb5ae"],
  ["assets/bin/Data/Managed/UnityEngine.UnityConnectModule.dll", 10240, "104d501a9ad16673df41cc19e67c22e7cf80b6548ae9dbc06ed78ff337112a1e"],
  ["assets/bin/Data/Managed/UnityEngine.UnityTestProtocolModule.dll", 8704, "a680fb2255fb687677011392e3298bdc0d2cc0347e3dba2bc986c30610f95bb1"],
  ["assets/bin/Data/Managed/UnityEngine.UnityWebRequestAssetBundleModule.dll", 11264, "e09df6101f4c6204cb8bc9920fbd4855af7f46195428c706290279c4c2da85da"],
  ["assets/bin/Data/Managed/UnityEngine.UnityWebRequestAudioModule.dll", 10752, "baf314ef85f1722a2357a924341a6dde570a997ef6f7ed017eedf9949d4aaabf"],
  ["assets/bin/Data/Managed/UnityEngine.UnityWebRequestModule.dll", 43008, "2842dc93826d4d11005bba1f2c640d94eaea4176e630439eefee4a7f81600508"],
  ["assets/bin/Data/Managed/UnityEngine.UnityWebRequestTextureModule.dll", 10752, "5038a31061ae346a23b83d6e58db5ab3fe8147820f760cd920e732ae595308cf"],
  ["assets/bin/Data/Managed/UnityEngine.UnityWebRequestWWWModule.dll", 19456, "867c9fe25a342c5981c9a489dcbcbfc9291027d95003cbabbbe2a416836af664"],
  ["assets/bin/Data/Managed/UnityEngine.VFXModule.dll", 38400, "ce36c3ca2e6cac819ac97d77458a07aecd2a004e1b9ec5bd05a9beeec11583e6"],
  ["assets/bin/Data/Managed/UnityEngine.VRModule.dll", 34816, "7b1c387a3f5e5f4571a3fee416baa487bb7d2635ee1ae1caea96e8740e212f74"],
  ["assets/bin/Data/Managed/UnityEngine.VehiclesModule.dll", 12288, "6f376465624976343343f7d29e62f528857a265d979fe6fa9c00d1caf4b441a6"],
  ["assets/bin/Data/Managed/UnityEngine.VideoModule.dll", 28672, "59629a763eb49041b901744439144f0c1af74338f3ce4e7d7aab9df92e94dc71"],
  ["assets/bin/Data/Managed/UnityEngine.WindModule.dll", 9728, "11db9bb1fa6133c097e3bd903a8aafcce0d455507ad1319220fa65a541667f69"],
  ["assets/bin/Data/Managed/UnityEngine.XRModule.dll", 53760, "c44e662ec536d69963607683d37997f3f2f57bb32929bcd80fdf7d00d742091b"],
  ["assets/bin/Data/Managed/UnityEngine.dll", 83456, "63696dc1fe94aedc06d48be7c39a36938fb4a5c87ee8cf3babcae426ab002208"]
 ]
}''')


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit(__doc__)
    want = {(s, h) for files in DONORS.values() for _, s, h in files if s}
    sizes = {s for s, _ in want}
    found = {}
    for p in Path(sys.argv[1]).rglob("*"):
        if p.is_file() and p.stat().st_size in sizes:
            data = p.read_bytes()
            key = (len(data), hashlib.sha256(data).hexdigest())
            if key in want:
                found.setdefault(key, data)
    missing = [n for files in DONORS.values() for n, s, h in files if s and (s, h) not in found]
    if missing:
        sys.exit("Not found in that folder:\n  " + "\n  ".join(missing) + "\nIs it Android Support 2019.4.18f1, fully unpacked?")
    out = Path(__file__).resolve().parent.parent / "donor"
    out.mkdir(exist_ok=True)
    for name, files in DONORS.items():
        with zipfile.ZipFile(out / name, "w", zipfile.ZIP_DEFLATED) as z:
            for n, s, h in files:
                z.writestr(zipfile.ZipInfo(n), found[(s, h)] if s else b"", zipfile.ZIP_DEFLATED)
        print("Wrote", out / name)


main()
