#!/usr/bin/env python3
"""Packages plugins/habitify into dist/packages/. Run: python3 scripts/package.py"""

import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "plugins/habitify"
OUT = ROOT / "dist/packages"  # the only folder this script deletes

# The build fails when a package differs from these lists: list a new file here to ship it.
SKILLS = {
    "daily-check-in": ["SKILL.md"],
    "get-back-on-track": ["SKILL.md"],
    "habit-progress": ["SKILL.md", "references/units.md"],
    "habit-setup": ["SKILL.md"],
    "reflection": ["SKILL.md"],
    "weekly-review": ["SKILL.md"],
}
SHARED = ["LICENSE", "README.md", "assets/icon.png"]
MANIFESTS = {
    "claude": [".claude-plugin/plugin.json", ".mcp.json"],
    "openai": ["plugin.json", "mcp.json"],
    "agent-plugin": ["plugin.json", "mcp.json"],
}

# The existing ChatGPT listing. An update must keep this name; raise the version for each release.
OPENAI_LISTING = {"name": "app-6943bb30f9248191b2c1a32eb46c3721", "version": "2.0.0"}

# OpenAI requires this in the uploaded ZIP. It is not in the source mcp.json because Claude's
# directory reads the repo folder, and an OAuth block there is what it rejected.
OPENAI_AUTH = {
    "type": "oauth",
    "authorizationUrl": "https://account.habitify.me/auth",
    "tokenUrl": "https://account.habitify.me/token",
    "registrationUrl": "https://account.habitify.me/reg",
    "client": {"mode": "dcr"},
    "baseScopes": ["openid", "profile", "email"],
}


def read(name):
    return json.loads((SOURCE / name).read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def stage(target):
    folder = OUT / target
    for name in SHARED + MANIFESTS[target]:
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE / name, folder / name)
    shutil.copytree(SOURCE / "skills", folder / "skills", ignore=shutil.ignore_patterns(".*"))
    return folder


def pack(folder, archive, expected):
    """Zips the folder's contents (no wrapper folder) and checks what went in."""
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zipped:
        for path in sorted(folder.rglob("*")):
            # macOS writes these next to files on external drives.
            if path.is_file() and path.name != ".DS_Store" and not path.name.startswith("._"):
                zipped.write(path, path.relative_to(folder).as_posix())
    with zipfile.ZipFile(archive) as zipped:
        actual = zipped.namelist()
    if sorted(actual) != sorted(expected):
        sys.exit(
            f"{archive.name} is wrong.\n"
            f"  unexpected: {sorted(set(actual) - set(expected))}\n"
            f"  missing: {sorted(set(expected) - set(actual))}"
        )
    print(f"\n{archive.relative_to(ROOT)}")
    print("\n".join(f"  {name}" for name in actual))


def main():
    version = read("plugin.json")["version"]
    if read(".claude-plugin/plugin.json")["version"] != version:
        sys.exit("plugin.json and .claude-plugin/plugin.json have different versions.")
    for server in read(".mcp.json")["mcpServers"].values():
        if set(server) - {"type", "url"}:
            sys.exit(".mcp.json may hold only type and url: Claude's directory rejects an OAuth block.")

    if OUT.exists():
        shutil.rmtree(OUT)
    folders = {target: stage(target) for target in MANIFESTS}

    write(folders["openai"] / "plugin.json", {**read("plugin.json"), **OPENAI_LISTING})
    mcp = read("mcp.json")
    for server in mcp["mcpServers"].values():
        server["extensions"] = {"com.openai": {"auth": OPENAI_AUTH}}
    write(folders["openai"] / "mcp.json", mcp)

    # Vendor-neutral: no client extensions.
    manifest = read("plugin.json")
    manifest.pop("extensions", None)
    write(folders["agent-plugin"] / "plugin.json", manifest)
    mcp = read("mcp.json")
    for server in mcp["mcpServers"].values():
        server.pop("extensions", None)
    write(folders["agent-plugin"] / "mcp.json", mcp)

    skill_files = [f"{skill}/{name}" for skill, names in SKILLS.items() for name in names]
    for target, folder in folders.items():
        expected = SHARED + MANIFESTS[target] + [f"skills/{name}" for name in skill_files]
        release = OPENAI_LISTING["version"] if target == "openai" else version
        pack(folder, OUT / f"habitify-{target}-{release}.zip", expected)

    # Skill folders only. Gemini Apps takes one skill per upload, so unzip and upload each folder.
    gemini = OUT / "gemini"
    shutil.copytree(SOURCE / "skills", gemini, ignore=shutil.ignore_patterns(".*"))
    pack(gemini, OUT / f"habitify-gemini-{version}.zip", skill_files)

    print()
    if shutil.which("claude"):
        command = ["claude", "plugin", "validate", "--strict", "--profile", "directory"]
        if subprocess.run(command + [str(folders["claude"])]).returncode:
            sys.exit("claude plugin validate failed.")
    else:
        print("claude CLI not found: skipped claude plugin validate.")


if __name__ == "__main__":
    main()
