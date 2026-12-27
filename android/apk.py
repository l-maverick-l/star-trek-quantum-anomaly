"""Build an unsigned Android APK or check a signed APK update."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
import zipfile


ANDROID = Path(__file__).resolve().parent
ROOT = ANDROID.parent
BUILD_DIR = ANDROID / "build"
BUILD_TOOLS = "36.0.0"
APP_ID = "com.startrek.quantumanomaly"
RELEASE_CERTIFICATE = "66cd28ea90b3bb354162841bd7b6a9830b3f14d923ffd760eb4eddbd89d30645"
ANDROID_NS = "http://schemas.android.com/apk/res/android"
WEB_SCRIPTS = (
    (
        "https://cdn.tailwindcss.com",
        "https://cdn.tailwindcss.com/3.4.17",
        "tailwind.js",
        "176e894661aa9cdc9a5cba6c720044cbbf7b8bd80d1c9a142a7c24b1b6c50d15",
    ),
    (
        "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js",
        "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js",
        "three.min.js",
        "9274bbcec8d96168626c732b5d31c775aa8cfb7eaa0599bec0c175908a2c1ce2",
    ),
)


def sdk_root():
    path = os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT")
    if not path:
        raise ValueError("Set ANDROID_HOME to your Android SDK directory.")
    return Path(path)


def sdk_tool(sdk, name):
    tools = sdk / "build-tools" / BUILD_TOOLS
    for suffix in (".exe", ".bat") if os.name == "nt" else ("",):
        path = tools / f"{name}{suffix}"
        if path.is_file():
            return path
    raise ValueError(f"Android Build Tools {BUILD_TOOLS} is missing {name} in {tools}.")


def run(*args, capture=False):
    return subprocess.run(args, check=True, text=True, stdout=subprocess.PIPE if capture else None).stdout


def stage_web_assets(assets):
    assets.mkdir()
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    for web_url, pinned_url, filename, digest in WEB_SCRIPTS:
        src = f'src="{web_url}"'
        if html.count(src) != 1:
            raise ValueError(f"Expected one web script tag for {web_url}. Update Android asset staging.")
        request = Request(pinned_url, headers={"User-Agent": "StarTrekQuantumAnomaly-build/1.0"})
        with urlopen(request, timeout=30) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Unexpected checksum for {pinned_url}.")
        (assets / filename).write_bytes(data)
        html = html.replace(src, f'src="{filename}"')
    (assets / "index.html").write_text(html, encoding="utf-8")


def build(args):
    sdk = sdk_root()
    aapt2, d8, zipalign = (sdk_tool(sdk, name) for name in ("aapt2", "d8", "zipalign"))
    android_jar = sdk / "platforms" / "android-36" / "android.jar"
    if not android_jar.is_file():
        raise ValueError("Install Android SDK Platform 36.")
    javac = shutil.which("javac")
    if not javac:
        raise ValueError("Install a JDK and put javac on PATH.")
    if not 1 <= args.version_code <= 2100000000:
        raise ValueError("Version code must be between 1 and 2100000000.")
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+){2}", args.version_name):
        raise ValueError("Version name must use the format major.minor.patch.")

    BUILD_DIR.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=BUILD_DIR) as temporary:
        work = Path(temporary)
        assets, classes, dex = (work / name for name in ("assets", "classes", "dex"))
        classes.mkdir()
        dex.mkdir()
        stage_web_assets(assets)

        manifest = ET.parse(ANDROID / "AndroidManifest.xml")
        manifest_root = manifest.getroot()
        ET.register_namespace("android", ANDROID_NS)
        manifest_root.set(f"{{{ANDROID_NS}}}versionName", args.version_name)
        manifest_root.set(f"{{{ANDROID_NS}}}versionCode", str(args.version_code))
        manifest_path = work / "AndroidManifest.xml"
        manifest.write(manifest_path, encoding="utf-8", xml_declaration=True)

        resources = work / "resources.zip"
        package = work / "unaligned.apk"
        aligned = work / "aligned.apk"
        run(aapt2, "compile", "--dir", ANDROID / "res", "-o", resources)
        run(aapt2, "link", "-I", android_jar, "--manifest", manifest_path,
            "-A", assets, "-o", package, resources)
        run(javac, "-Xlint:-options", "--release", "8", "-classpath", android_jar,
            "-d", classes, *sorted((ANDROID / "src").rglob("*.java")))
        min_sdk = manifest_root.find("uses-sdk").attrib[f"{{{ANDROID_NS}}}minSdkVersion"]
        run(d8, "--min-api", min_sdk, "--lib", android_jar, "--output", dex,
            *sorted(classes.rglob("*.class")))
        with zipfile.ZipFile(package, "a", compression=zipfile.ZIP_DEFLATED) as archive:
            for compiled in sorted(dex.glob("classes*.dex")):
                archive.write(compiled, compiled.name)
        run(zipalign, "-f", "4", package, aligned)
        run(zipalign, "-c", "4", aligned)
        output = BUILD_DIR / f"StarTrekQuantumAnomaly-{args.version_name}-{args.version_code}-unsigned.apk"
        aligned.replace(output)
    print(f"Unsigned APK: {output}")


def apk_metadata(apk, aapt2):
    output = run(aapt2, "dump", "badging", apk, capture=True)
    match = re.search(r"^package: name='([^']+)' versionCode='(\d+)' versionName='([^']*)'", output, re.M)
    if not match:
        raise ValueError(f"Could not read the package ID and version from {apk}.")
    package, code, version = match.groups()
    if package != APP_ID:
        raise ValueError(f"{apk} uses package ID {package}. Expected {APP_ID}.")
    return int(code), version


def check_signature(apk, apksigner):
    output = run(apksigner, "verify", "--print-certs", apk, capture=True)
    fingerprints = re.findall(r"^Signer #\d+ certificate SHA-256 digest: ([0-9a-f]+)$", output, re.M | re.I)
    if [fingerprint.lower() for fingerprint in fingerprints] != [RELEASE_CERTIFICATE]:
        raise ValueError(f"{apk} is signed with a different certificate from the published APKs.")


def verify_update(args):
    sdk = sdk_root()
    aapt2, apksigner = (sdk_tool(sdk, name) for name in ("aapt2", "apksigner"))
    old_code, old_version = apk_metadata(args.installed_apk, aapt2)
    new_code, new_version = apk_metadata(args.update_apk, aapt2)
    if new_code <= old_code:
        raise ValueError(f"Update version code {new_code} must be higher than installed version code {old_code}.")
    for apk in (args.installed_apk, args.update_apk):
        check_signature(apk, apksigner)
    print(f"Update checks passed for {APP_ID}: {old_version} ({old_code}) to {new_version} ({new_code}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    builder = commands.add_parser("build", help="build an unsigned APK")
    builder.add_argument("--version-name", required=True)
    builder.add_argument("--version-code", type=int, required=True)
    builder.set_defaults(handler=build)
    verifier = commands.add_parser("verify-update", help="verify signed APK package, version, and certificate")
    verifier.add_argument("installed_apk", type=Path)
    verifier.add_argument("update_apk", type=Path)
    verifier.set_defaults(handler=verify_update)
    args = parser.parse_args()
    try:
        args.handler(args)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
