"""Offline contract checks. Run with python -m unittest discover -s tests -v."""
import io
import json
import posixpath
import re
import struct
import unittest
import xml.etree.ElementTree as ET
from pathlib import PurePosixPath
from unittest.mock import patch
from zipfile import ZipFile

from tools import package


def unpack(blob):
    with ZipFile(io.BytesIO(blob)) as z:
        names = z.namelist()
        if len(names) != len(set(n.casefold() for n in names)):
            raise ValueError("Duplicate archive paths")
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts or "\\" in name or ":" in name:
                raise ValueError("Unsafe archive path")
        return {name: z.read(name) for name in names}


def text_links(content):
    return re.findall(r"!?\[[^\]]*\]\(([^)\s]+)\)", content.decode())


class ReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.assets = package.release()
        cls.version = package.version()
        cls.full = unpack(cls.assets[f"idea2stack-v{cls.version}.skill"])
        cls.plugin = unpack(cls.assets[f"idea2stack-plugin-v{cls.version}.zip"])
        cls.single = cls.assets["SKILL.md"].decode()

    def test_rebuild_is_identical(self):
        self.assertEqual(self.assets, package.release())
        self.assertEqual(len(self.assets), 3)

    def test_documented_skill_structure(self):
        self.assertEqual(set(self.full), {
            "idea2stack/SKILL.md", "idea2stack/agents/openai.yaml",
            "idea2stack/references/handoff.md", "idea2stack/references/research.md",
            "idea2stack/references/verification.md", "idea2stack/LICENSE",
        })
        for path, data in self.full.items():
            if path != "idea2stack/LICENSE":
                self.assertEqual(data, self.plugin["skills/" + path])
        self.assertEqual(set(self.plugin), {
            *package.PLUGIN_EXTRAS,
            *("skills/idea2stack/" + name for name in package.SKILL_FILES),
        })

    def test_single_file_behavioral_instructions_match(self):
        # Expand headings and links back to the source format. Check whole bodies,
        # including safety clauses, rather than a handful of expected words.
        start = self.single.split("\n## Research guide\n")[0]
        for slug in package.GUIDES:
            guide = self.full[f"idea2stack/references/{slug}.md"].decode()
            start = start.replace(f"](#{slug}-guide)", f"](references/{slug}.md)")
            expected = re.sub(r"^(#+) ", r"#\1 ", guide, flags=re.M)
            self.assertEqual(self.single.count(expected.strip()), 1)
        self.assertEqual(start.strip(), self.full["idea2stack/SKILL.md"].decode().strip())
        for url in text_links(self.assets["SKILL.md"]):
            self.assertTrue(url.startswith("#"), url)
            self.assertIn("## " + url[1:].replace("-", " ").capitalize(), self.single)

    def test_license_follows_every_asset(self):
        license_data = self.plugin["LICENSE"]
        self.assertEqual(license_data, self.full["idea2stack/LICENSE"])
        self.assertIn(license_data.decode().strip(), self.single)

    def test_both_plugin_manifests_are_reachable(self):
        for manifest, catalog in zip(package.MANIFESTS, package.CATALOGS):
            meta = json.loads(self.plugin[manifest])
            store = json.loads(self.plugin[catalog])
            entry, = store["plugins"]
            self.assertEqual(store["name"], "idea2stack")
            self.assertEqual(meta["name"], entry["name"])
            src = entry["source"]
            root = src if isinstance(src, str) else src["path"]
            expected = posixpath.normpath(posixpath.join(
                root, meta.get("skills", "skills"), meta["name"], "SKILL.md"))
            self.assertIn(expected, self.plugin)
            self.assertTrue(self.plugin[expected].startswith(b"---\nname: idea2stack\n"))
            self.assertNotIn("hooks", meta)
            self.assertNotIn("mcpServers", meta)

    def test_no_unintended_executables_or_local_paths(self):
        for name, data in self.plugin.items():
            self.assertNotRegex(name.lower(), r"(^|/)\.(git|env|local)(/|$)")
            self.assertNotIn(PurePosixPath(name).suffix,
                             {".py", ".exe", ".js", ".sh", ".cmd", ".ps1"})
            if not name.endswith(".png"):
                self.assertNotRegex(data.decode(), r"(?i)([a-z]:[\\/]+users[\\/]|/home/[^/]+/|/Users/[^/]+/|ghp_[a-z0-9]{16,})")

    def test_published_links(self):
        for tree in (self.full, self.plugin):
            for path, data in tree.items():
                if not path.endswith(".md"):
                    continue
                for link in text_links(data):
                    if link.startswith("https://"):
                        continue
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(path), link))
                    self.assertIn(target, tree, (path, link))
        for name in ("README.md", "docs/README.zh-CN.md", "docs/install.md", "docs/install.zh-CN.md"):
            urls = text_links(self.plugin[name])
            prefix = f"https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v{self.version}/"
            self.assertSetEqual({url for url in urls if "/releases/download/" in url},
                                {prefix + asset for asset in self.assets}, name)

    def test_brand_assets(self):
        icon = self.plugin[".claude-plugin/icon.png"]
        self.assertTrue(icon.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertEqual(struct.unpack(">II", icon[16:24]), (512, 512))
        for name in ("hero", "icon"):
            svg = ET.fromstring(package.read_file(package.ROOT / f"docs/assets/{name}.svg"))
            for node in svg.iter():
                self.assertNotIn(node.tag.split("}")[-1], ("script", "foreignObject", "image"))
                for key, value in node.attrib.items():
                    if key.endswith("href"):
                        self.assertTrue(value.startswith("#"))

    def test_repository_docs_and_tag_links(self):
        repo = "https://github.com/hujizhou35-cmd/Idea2Stack"
        tag = f"{repo}/blob/v{self.version}/"
        for directory in ["docs", "tests", "skills/idea2stack"]:
            for path in (package.ROOT / directory).rglob("*.md"):
                for link in text_links(package.read_file(path)):
                    if link.startswith("https://") and not link.startswith(tag):
                        continue
                    target = (package.ROOT / link[len(tag):] if link.startswith(tag)
                              else path.parent / link.partition("#")[0]).resolve()
                    self.assertTrue(target.is_relative_to(package.ROOT))
                    self.assertTrue(target.is_file(), (path.name, link))
        for page in ("README.md", "docs/README.zh-CN.md"):
            self.assertIn(tag + "docs/verification.md", text_links(self.plugin[page]))

    def test_no_source_tree_dependency_in_single_file(self):
        self.assertNotIn("references/", self.single)
        self.assertNotIn("docs/", self.single)
        self.assertIn("TECH_STACK.md", self.single)
        self.assertTrue(self.single.startswith("---\nname: idea2stack\n"))

    def test_broken_references_are_rejected(self):
        files = {name: self.full["idea2stack/" + name] for name in package.SKILL_FILES}
        files["SKILL.md"] = files["SKILL.md"].replace(b"(references/handoff.md)", b"(other.md)")
        with self.assertRaises(ValueError):
            package.standalone(files)

    def test_mismatched_plugin_versions_are_rejected(self):
        get = package.read_file

        def broken(path):
            src = get(path)
            if path == package.ROOT / ".claude-plugin/plugin.json":
                doc = json.loads(src)
                doc["version"] = "999.0.0"
                return json.dumps(doc).encode()
            return src

        with patch.object(package, "read_file", side_effect=broken):
            with self.assertRaises(ValueError):
                package.release()


if __name__ == "__main__":
    unittest.main()
