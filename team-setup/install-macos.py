#!/usr/bin/env python3
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile

MARKET = "research-delivery-team"
PLUGIN = "research-report-delivery"
LABEL = "team.research-delivery.codex-upgrade"
HOME_DIR = Path.home()


def repo_url(value):
    match = re.fullmatch(r"(?:https://github\.com/)?([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?", value.strip(), re.I)
    if not match or match[2] in {".", ".."}:
        raise ValueError("Enter a GitHub repository as owner/repo or a full HTTPS github.com URL.")
    return f"https://github.com/{match[1]}/{match[2]}.git"


def capture(*args):
    return subprocess.check_output(args, text=True, cwd=HOME_DIR)


def install(source):
    if sys.platform != "darwin":
        raise ValueError("This installer runs on macOS.")
    candidates = [shutil.which("codex")]
    for folder in [Path("/Applications"), HOME_DIR / "Applications"]:
        for relative in ["ChatGPT.app/Contents/Resources/codex-cli/bin/codex",
                         "Codex.app/Contents/Resources/codex"]:
            candidates.append(str(folder / relative))
    codex = next((p for p in candidates if p and os.path.isabs(p) and os.access(p, os.X_OK)
                  and subprocess.run([p, "plugin", "marketplace", "upgrade", "--help"],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0), None)
    if not codex:
        raise ValueError("Install or update the official Codex CLI, add codex to PATH, and try again.")
    source = repo_url(source)
    environment = {"GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "Never",
                   "PATH": os.pathsep.join(p for p in os.get_exec_path() if os.path.isabs(p))}
    if os.environ.get("CODEX_HOME"):
        environment["CODEX_HOME"] = str(Path(os.environ["CODEX_HOME"]).resolve())
    os.environ.update(environment)
    definition = {"Label": LABEL, "ProgramArguments": [codex, "plugin", "marketplace", "upgrade", MARKET],
                  "EnvironmentVariables": environment, "WorkingDirectory": str(HOME_DIR),
                  "RunAtLoad": True, "StartCalendarInterval": {"Hour": 10, "Minute": 0}}
    plist = HOME_DIR / "Library" / "LaunchAgents" / (LABEL + ".plist")
    domain = f"gui/{os.getuid()}"
    loaded = subprocess.run(["launchctl", "print", f"{domain}/{LABEL}"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    if plist.is_symlink() or (loaded and not plist.exists()) or (plist.exists() and plistlib.loads(plist.read_bytes()) != definition):
        raise ValueError(f"A login job with this name already uses different settings. Check {plist} before continuing.")
    capture(codex, "login", "status")
    catalog = json.loads(capture(codex, "plugin", "marketplace", "list", "--json"))["marketplaces"]
    for item in catalog:
        if item["name"] == MARKET:
            origin = item.get("marketplaceSource") or {}
            if origin.get("sourceType") != "git" or repo_url(origin.get("source", "")).lower() != source.lower():
                raise ValueError("The team marketplace name already points to a different source. Contact the maintainer.")
    with tempfile.TemporaryDirectory() as folder:
        capture("git", "clone", "--quiet", "--depth=1", "--no-checkout", "--single-branch", "--branch", "main", source, folder)
        manifest = json.loads(capture("git", "-C", folder, "show", "HEAD:.agents/plugins/marketplace.json"))
        if manifest.get("name") != MARKET or not any(p.get("name") == PLUGIN for p in manifest.get("plugins", [])):
            raise ValueError("The repository’s main branch does not list the expected marketplace and plugin. Check the repository URL.")
    added = json.loads(capture(codex, "plugin", "marketplace", "add", source, "--ref", "main", "--json"))
    if added["marketplaceName"] != MARKET:
        raise ValueError("Codex returned an unexpected marketplace name. Contact the maintainer.")
    capture(codex, "plugin", "add", f"{PLUGIN}@{MARKET}", "--json")
    plist.parent.mkdir(parents=True, exist_ok=True)
    if not plist.exists():
        with plist.open("xb") as handle:
            plistlib.dump(definition, handle)
    if not loaded:
        subprocess.run(["launchctl", "bootstrap", domain, str(plist)], check=True)
    print("Installation complete. Open a new Codex chat. The marketplace refreshes at login and daily at 10:00 a.m. local time.")


if __name__ == "__main__":
    try:
        if len(sys.argv) > 2:
            raise ValueError("Usage: python3 install-macos.py [owner/repo]")
        install(sys.argv[1] if len(sys.argv) == 2 else input("Team GitHub repository (owner/repo): "))
    except (OSError, ValueError, KeyError, subprocess.SubprocessError, plistlib.InvalidFileException) as error:
        sys.exit(f"Installation did not complete: {error}")
