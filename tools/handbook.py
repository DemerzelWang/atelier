"""Build the standalone example book and the Markdown examples. No online services."""
from pathlib import Path
import base64
import json
import yaml
from package import ROOT, SKILLS, check, read_json


def build():
    cases=read_json("examples/cases.json")
    entries=[]
    for key in ("creative-director","visual-critique","reference-analysis","creative-exploration","prompt-adapter"):
        p=ROOT/"skills"/key/"agents/openai.yaml"
        entries.append(yaml.safe_load(p.read_bytes())["interface"])
    check(set(c["skill"] for c in cases)==SKILLS|{None}, "Incomplete example coverage")
    check(len(cases)==11 and len({c["id"] for c in cases})==11,"Unexpected sample set")
    template=Path(__file__).with_name("handbook.html").read_text(encoding="utf8")
    raw=template.replace("@VERSION@",read_json("plugin.json")["version"])
    for icon,token in [("mark","@LIGHT@"),("mark-dark","@DARK@")]:
        data=(ROOT/"assets"/(icon+".png")).read_bytes()
        raw=raw.replace(token,"data:image/png;base64,"+base64.b64encode(data).decode())
    sample=json.dumps(dict(entries=entries,cases=cases),ensure_ascii=False,separators=(",",":")).replace("<",r"\u003c")
    raw=raw.replace("@DATA@",sample)
    check(all(s not in raw for s in ("@DATA@","@LIGHT@","@DARK@","@VERSION@")),"Unresolved field")
    out=ROOT/"dist"
    out.mkdir(exist_ok=True)
    (out/"atelier-examples.html").write_text(raw,encoding="utf-8",newline="\n")
    md=["# Atelier · 11 个实战样例", "[中文与英文说明 / Bilingual guide](../README.md) · [离线手册 / Offline handbook](https://github.com/DemerzelWang/atelier/releases/latest/download/atelier-examples.html)", "这些是按工作流编写的示范，未声称自动运行了模型评测。These are authored examples, not a benchmark. The examples use Chinese requests and show how to control the output language."]
    for n,c in enumerate(cases,1):
        check(c["num"]==f"{n:02d}" and c["out"] and c["check"],"Incomplete example")
        md.extend(["## "+c["num"]+"　"+c["title"],c["brief"],"> "+(("$atelier:"+c["skill"]+" ") if c["skill"] else "")+c["input"]])
        for label,body in c["out"]:
            md.extend(["### "+label,body])
        md.append("**检查重点**　"+c["check"])
    (ROOT/"examples/README.md").write_text("\n\n".join(md)+"\n",encoding="utf8",newline="\n")
    print("Built Markdown and offline HTML for",len(cases),"examples")


if __name__=="__main__":
    build()
