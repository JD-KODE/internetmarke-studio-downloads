"""Publish only the verified Windows setup and checksum for Heimatkraft Shopstudio."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time
from urllib.request import urlopen


REPO = "JD-KODE/internetmarke-studio-downloads"
API = "https://api.github.com/repos/" + REPO


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


def verify_public(tag, name, size, digest):
    refs_url = API + "/git/matching-refs/tags/shopstudio-v"
    with urlopen(refs_url, timeout=30) as response:
        refs = {row["ref"] for row in json.load(response)}
    if "refs/tags/" + tag not in refs:
        raise ValueError("Versionsindex noch nicht aktualisiert")
    with urlopen(API + "/releases/tags/" + tag, timeout=30) as response:
        release = json.load(response)
    if release["draft"] or release["prerelease"] or release["tag_name"] != tag:
        raise ValueError("Öffentliche Freigabe fehlt")
    prefix = f"https://github.com/{REPO}/releases/download/{tag}/"
    with urlopen(prefix + name.removesuffix(".exe").removesuffix(".zip") + ".sha256", timeout=30) as response:
        if response.read(257).decode("utf-8-sig").strip().lower() != digest:
            raise ValueError("Öffentliche Prüfsumme stimmt nicht")
    with urlopen(prefix + name, timeout=90) as response:
        h = hashlib.sha256()
        count = 0
        while block := response.read(1024 * 1024):
            h.update(block)
            count += len(block)
            if count > size:
                raise ValueError("Öffentlicher Download zu groß")
    if count != size or h.hexdigest() != digest:
        raise ValueError("Öffentlicher Download stimmt nicht")


def main():
    if os.environ["GH_REPO"].lower() != REPO.lower():
        raise ValueError("Falsches Downloadrepository")
    info = json.loads(Path("shopstudio/delivery.json").read_text())
    version = info["version"]
    if not re.fullmatch(r"(?:0|[1-9][0-9]{0,4})(?:\.(?:0|[1-9][0-9]{0,4})){2}", version):
        raise ValueError("Ungültige Versionsnummer")
    name = f"Heimatkraft-Shopstudio-Setup-{version}.exe"
    tag = "shopstudio-v" + version
    size, digest = info["size"], info["sha256"]
    if not 0 < size <= 350_000_000 or not re.fullmatch("[a-f0-9]{64}", digest):
        raise ValueError("Ungültige Dateidaten")
    if "installer_blobs" not in info:
        wait_public(tag, name, size, digest)
        return
    with tempfile.TemporaryDirectory() as scratch:
        exe = Path(scratch) / name
        sums = exe.with_suffix(".sha256")
        parts = info["installer_blobs"]
        if not isinstance(parts, list) or not 1 <= len(parts) <= 400:
            raise ValueError("Ungültige Lieferdatei")
        with exe.open("wb") as target:
            for part in parts:
                if not re.fullmatch("[a-f0-9]{40}", part):
                    raise ValueError("Ungültiger Archivteil")
                blob = json.loads(gh("api", f"repos/{REPO}/git/blobs/{part}"))
                if blob["sha"] != part or blob["encoding"] != "base64" or not 0 < blob["size"] <= 2 * 1024 * 1024:
                    raise ValueError("Ungültiger Archivteil")
                target.write(base64.b64decode(blob["content"]))
                if target.tell() > size:
                    raise ValueError("Installer größer als angekündigt")
        with exe.open("rb") as source:
            if source.read(2) != b"MZ" or exe.stat().st_size != size:
                raise ValueError("Windows-Installer unvollständig")
            source.seek(0)
            if hashlib.file_digest(source, "sha256").hexdigest() != digest:
                raise ValueError("Prüfsumme des Installers stimmt nicht")
        sums.write_text(digest + "\n", encoding="ascii")
        notes = Path(scratch) / "notes.md"
        notes.write_text(info["notes"], encoding="utf-8")
        releases = json.loads(gh("release", "list", "--limit", "1000", "--json", "tagName,isDraft"))
        match = next((r for r in releases if r["tagName"] == tag), None)
        if not match:
            gh("release", "create", tag, "--draft", "--latest=false", "--title",
               "Heimatkraft Shopstudio " + version, "--notes-file", str(notes))
        if not match or match["isDraft"]:
            def assets():
                release = json.loads(gh("release", "view", tag, "--json", "databaseId,isDraft,isPrerelease"))
                if not release["isDraft"] or release["isPrerelease"]:
                    raise ValueError("Stabiler Entwurf erforderlich")
                rows = json.loads(gh("api", f"repos/{REPO}/releases/{int(release['databaseId'])}/assets"))
                return {a["name"]: a for a in rows}
            files = [exe, sums]
            current = assets()
            if set(current) - {file.name for file in files}:
                raise ValueError("Unerwartete Dateien im Entwurf")
            for file in files:
                if file.name not in current:
                    gh("release", "upload", tag, str(file))
            current = assets()
            for file in files:
                with file.open("rb") as src:
                    expected = "sha256:" + hashlib.file_digest(src, "sha256").hexdigest()
                asset = current[file.name]
                if asset["size"] != file.stat().st_size or asset["digest"] != expected:
                    raise ValueError("Hochgeladene Datei weicht vom geprüften Installer ab")
            gh("release", "edit", tag, "--draft=false", "--latest=false", "--notes-file", str(notes))
    wait_public(tag, name, size, digest)


def wait_public(tag, name, size, digest):
    for attempt in range(10):
        try:
            verify_public(tag, name, size, digest)
            print(f"{tag}: anonymer Updateabruf, Dateigröße und SHA-256 bestätigt")
            return
        except (OSError, ValueError):
            if attempt == 9:
                raise
            time.sleep(20)


if __name__ == "__main__":
    main()
