"""Validate the public source and build the runtime-only ZIP, offline."""
from __future__ import annotations
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"creative-director", "creative-exploration", "visual-critique",
          "reference-analysis", "prompt-adapter"}
MANIFESTS = ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json")


def check(value, message):
    if not value:
        raise ValueError(message)


def read_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def runtime():
    names = [*MANIFESTS, "LICENSE", "assets/mark.png", "assets/mark-dark.png"]
    names += [p.relative_to(ROOT).as_posix() for p in (ROOT / "references").glob("*.md")]
    for key in sorted(SKILLS):
        names += [f"skills/{key}/SKILL.md", f"skills/{key}/agents/openai.yaml"]
    files = {}
    for name in sorted(names):
        path = ROOT / name
        check(path.resolve().is_relative_to(ROOT) and not path.is_symlink(), name)
        data = path.read_bytes()
        check(data and len(data) <= 1048576, name)
        if name.endswith(".png"):
            check(data.startswith(b"\x89PNG\r\n\x1a\n"), f"Not a PNG: {name}")
        else:
            text = data.decode("utf-8")
            check(not text.startswith("\ufeff"), f"Unexpected BOM: {name}")
            check(not re.search(r"(?i)([A-Z]:[\\/]Users[\\/]|/Users/|/home/\w+/|gh[pousr]_\w{32,}|github_pat_\w{25,}|BEGIN [A-Z ]*PRIVATE KEY)",text),
                  f"Review private content in {name}")
        files[name] = data
    return files


def validate(files):
    portable, codex, claude = map(read_json, MANIFESTS)
    check(portable["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Portable schema")
    for key in ("name","version","author","license","repository","description"):
        check(portable[key] == codex[key] == claude[key], f"Manifest mismatch: {key}")
    check(portable["name"] == "atelier" and portable["license"] == "MIT", "Package identity")
    version = portable["version"]
    check(re.fullmatch(r"\d+\.\d+\.\d+", version), "Version")
    ui = portable["extensions"]["com.openai"]["interface"]
    check(codex["interface"] == ui and codex["skills"] == "./skills/", "Codex compatibility")
    check(ui["category"] == "Creativity" and 0 < len(ui["shortDescription"]) <= 30, "Listing")
    for key in ("logo", "logoDark", "composerIcon", "composerIconDark"):
        check(ui[key].removeprefix("./") in files, key)
    market = read_json(".agents/plugins/marketplace.json")
    check(market["name"] == "atelier-community" and len(market["plugins"]) == 1, "Catalog")
    entry = market["plugins"][0]
    check(entry["name"] == "atelier" and entry["source"] == {"source":"local","path":"./"},"Catalog root")
    dirs = {p.parent.name for p in (ROOT/"skills").glob("*/SKILL.md")}
    check(dirs == SKILLS, "Unexpected skill inventory")
    for key in sorted(SKILLS):
        doc = files[f"skills/{key}/SKILL.md"].decode("utf8").replace("\r\n", "\n")
        match = re.match(r"^---\n(.*?)\n---\n",doc,re.S)
        check(match, key)
        meta = yaml.safe_load(match[1])
        check(meta["name"] == key and 0 < len(meta["description"]) <= 1024, key)
        config = yaml.safe_load(files[f"skills/{key}/agents/openai.yaml"])
        info = config["interface"]
        check(re.search(r"[\u3400-\u9fff]", info["short_description"]), key)
        check(info["default_prompt"].startswith(f"$atelier:{key} "), key)
        check(config["policy"]["allow_implicit_invocation"] is True, key)
    graph = {}
    for name,data in files.items():
        if not name.endswith(".md"):
            continue
        graph[name]=set()
        for target in re.findall(r"\]\(([^)]+)\)",data.decode("utf-8")):
            link = (ROOT/name).parent.joinpath(target).resolve().relative_to(ROOT).as_posix()
            check(link in files, f"Broken runtime link {name} -> {target}")
            graph[name].add(link)
    refs = {key for key in graph if key.startswith("references/")}
    for key in SKILLS:
        seen = set()
        pending = [f"skills/{key}/SKILL.md"]
        while pending:
            k = pending.pop()
            if k not in seen:
                seen.add(k)
                pending.extend(graph.get(k, ()))
        check(refs and refs <= seen, f"Unreachable references: {key}")
    print(f"{len(SKILLS)} skills, {len(refs)} references, {sum(map(len, graph.values()))} links verified.")
    return version


def archive(version,files):
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    target = out / f"atelier-{version}.zip"
    with ZipFile(target,"w",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in files.items():
            info=ZipInfo("atelier/"+name, (2026,1,1,0,0,0))
            info.create_system=3
            info.external_attr=0o100644<<16
            z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(target) as z:
        check(len(z.namelist())==len(files) and z.testzip() is None,"ZIP structure")
        for name,data in files.items():
            check(z.read("atelier/"+name)==data,name)
    print(f"{target.name} · {len(files)} files · SHA256 {hashlib.sha256(target.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    if sys.argv[1:] not in ([],["--check"]):
        sys.exit("Usage: python tools/package.py [--check]")
    files=runtime()
    version=validate(files)
    if len(sys.argv)==1:
        archive(version,files)
