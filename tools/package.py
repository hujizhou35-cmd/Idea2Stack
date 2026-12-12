"""Build the three release formats from one skill. Python 3.10+, standard library."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "idea2stack"
GUIDES = ("research", "verification", "handoff")
MANIFESTS = (".codex-plugin/plugin.json", ".claude-plugin/plugin.json")
CATALOGS = (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json")
PLUGIN_EXTRAS = (*MANIFESTS, *CATALOGS, ".claude-plugin/icon.png", "README.md",
                 "docs/assets/hero.svg", "docs/README.zh-CN.md", "docs/install.md",
                 "docs/install.zh-CN.md", "docs/example.md", "docs/example.zh-CN.md",
                 "LICENSE")
SKILL_FILES = ("SKILL.md", "agents/openai.yaml", *(f"references/{s}.md" for s in GUIDES))


def read_file(path: Path) -> bytes:
    if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
        raise ValueError(f"Refusing unexpected path {path}")
    data = path.read_bytes()
    if path.suffix != ".png":
        data = data.decode("utf-8").replace("\r\n", "\n").encode()
    return data


def version() -> str:
    manifests = [json.loads(read_file(ROOT / path)) for path in MANIFESTS]
    v = manifests[0]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", v):
        raise ValueError("Expected a three-part release version")
    for obj in manifests:
        if (obj["name"], obj["version"], obj["license"]) != ("idea2stack", v, "MIT"):
            raise ValueError("Plugin metadata disagrees")
    for path in CATALOGS:
        catalog = json.loads(read_file(ROOT / path))
        item, = catalog["plugins"]
        src = item["source"]
        src = src["path"] if isinstance(src, dict) else src
        if (catalog["name"], item["name"], item.get("version", v), src) != (
                "idea2stack", "idea2stack", v, "./"):
            raise ValueError(f"Marketplace metadata disagrees in {path}")
    return v


def standalone(files: dict[str, bytes]) -> bytes:
    body = files["SKILL.md"].decode().rstrip()
    sections = []
    for slug in GUIDES:
        path = f"references/{slug}.md"
        guide = files[path].decode().strip()
        title = guide.splitlines()[0]
        anchor = "#" + title.removeprefix("# ").lower().replace(" ", "-")
        if not title.startswith("# ") or f"]({path})" not in body:
            raise ValueError(f"Broken guide reference {path}")
        body = body.replace(f"]({path})", f"]({anchor})")
        sections.append(re.sub(r"^(#+) ", r"#\1 ", guide, flags=re.M))
    license_text = read_file(ROOT / "LICENSE").decode().strip()
    return ("\n\n".join([body, *sections, "## License", license_text]) + "\n").encode()


def archive(files: dict[str, bytes]) -> bytes:
    # Stored, sorted and timestamped once so archive hashes don't depend on zlib or mtimes.
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_STORED) as result:
        for name, content in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            result.writestr(info, content)
    return stream.getvalue()


def release() -> dict[str, bytes]:
    v = version()
    src = {name: read_file(SKILL / name) for name in SKILL_FILES}
    full = {f"idea2stack/{name}": data for name, data in src.items()}
    full["idea2stack/LICENSE"] = read_file(ROOT / "LICENSE")
    plugin = {f"skills/idea2stack/{name}": data for name, data in src.items()}
    plugin.update({name: read_file(ROOT / name) for name in PLUGIN_EXTRAS})
    return {
        f"idea2stack-v{v}.skill": archive(full),
        f"idea2stack-plugin-v{v}.zip": archive(plugin),
        "SKILL.md": standalone(src),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare dist with a fresh build")
    args = parser.parse_args()
    output = ROOT / "dist"
    assets = release()
    if not args.check:
        output.mkdir(exist_ok=True)
    for name, data in assets.items():
        path = output / name
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            raise SystemExit(f"Unexpected destination {path}")
        if args.check:
            if not path.is_file() or data != path.read_bytes():
                raise SystemExit(f"Stale or missing artifact: {name}")
        else:
            path.write_bytes(data)
        print(hashlib.sha256(data).hexdigest(), name)


if __name__ == "__main__":
    main()
