#!/usr/bin/env python3
# Copyright © 2016-2025 The SENTIENT Authors
"""Rule node facts from the SENTIENT source tree.

  tools/rule_nodes.py <path to SENTIENT checkout>    -> data/rule-nodes.json

For every node of the rule chain editor: its name and group, what the editor
says about it, its outputs, its default configuration, and the fields of its
settings form with the labels and hints the editor shows (English texts).
tools/rule_node_pages.py turns that file into the node pages.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUP = {"Filter": "filter", "Enrichment": "enrichment", "Transformation": "transformation",
         "Action": "action", "External": "external", "Flow": "flow"}


def rust_string(expr):
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', expr)
    return "".join(json.loads('"' + p.replace("\\\n", "") + '"') for p in parts)


def rust_json(src):
    """serde_json::json!({...}) body -> Python value (the bodies are plain JSON plus trailing commas and comments)."""
    src = re.sub(r"^\s*//.*$", "", src, flags=re.M)
    src = re.sub(r",(\s*[}\]])", r"\1", src)
    try:
        return json.loads(src)
    except Exception:
        return None


def registry(st):
    s = (st / "rule-engine/src/compatibility/node_registry.rs").read_text(encoding="utf-8")
    s = s[:s.index("fn default() -> Self")]
    out = []
    for e in re.split(r"self\.register\(NodeRegistryEntry::new\(", s)[1:]:
        m = re.match(r'\s*"([^"]+)",\s*"([^"]+)",\s*ComponentDescriptor::new\(\s*"[^"]+",\s*"([^"]+)",\s*ComponentType::(\w+)', e)
        d = {"class": m.group(1), "id": m.group(2), "name": m.group(3), "group": GROUP[m.group(4)]}
        for k in ("description", "details"):
            mm = re.search(k + r':\s*((?:concat!\((?:[^()]|\([^()]*\))*\)|"(?:[^"\\]|\\.)*"))', e, re.S)
            d[k] = rust_string(mm.group(1)) if mm else ""
        mm = re.search(r"relation_types:\s*vec!\[(.*?)\]", e, re.S)
        d["outputs"] = re.findall(r'"([^"]*)"', mm.group(1)) if mm else []
        d["custom_outputs"] = bool(re.search(r"custom_relations:\s*true", e))
        mm = re.search(r'config_directive:\s*Some\("([^"]+)"', e)
        d["form"] = mm.group(1) if mm else None
        mm = re.search(r"default_configuration:\s*serde_json::json!\((.*?)\),\s*\n\s*icon:", e, re.S)
        d["defaults"] = rust_json(mm.group(1)) if mm else None
        out.append(d)
    return out


def flatten(d, pre=""):
    out = {}
    for k, v in (d or {}).items():
        if isinstance(v, dict):
            out.update(flatten(v, pre + k + "."))
        else:
            out[pre + k] = v
    return out


KEY = re.compile(r"'?((?:rule-node-config|[a-z][a-z0-9-]+)\.[a-z0-9][a-z0-9.-]+[a-z0-9])'?")
SKIP = re.compile(r"(required|-range|-pattern|placeholder|invalid|\.add-|no-.*-found|-error|at-least|chip-help|max-length|min-|max-)")


def form_fields(st, directive, texts):
    """Fields of a settings form, in screen order: [{key, label, hint}]."""
    if not directive or directive == "tbNodeEmptyConfig":
        return []
    sel = re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), directive)
    base = st / "ui-ngx/src/app/modules/home/components/rule-node"
    html = None
    for ts in base.rglob("*.component.ts"):
        t = ts.read_text(encoding="utf-8")
        if re.search(r"selector:\s*'%s'" % re.escape(sel), t):
            m = re.search(r"templateUrl:\s*'\./([^']+)'", t)
            if m:
                html = (ts.parent / m.group(1)).read_text(encoding="utf-8")
            break
    if not html:
        return []
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)

    def text(k):
        cur = texts
        for part in k.split("."):
            cur = cur.get(part) if isinstance(cur, dict) else None
            if cur is None:
                return None
        return cur if isinstance(cur, str) else None

    from html.parser import HTMLParser

    class Node:
        def __init__(self, tag, attrs, parent):
            self.tag, self.attrs, self.parent, self.kids, self.text = tag, dict(attrs), parent, [], ""

    VOID = {"input", "br", "img", "hr", "meta", "link"}

    class P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.root = self.cur = Node("root", [], None)

        def handle_starttag(self, tag, attrs):
            n = Node(tag, attrs, self.cur)
            self.cur.kids.append(n)
            if tag not in VOID:
                self.cur = n

        def handle_startendtag(self, tag, attrs):
            self.cur.kids.append(Node(tag, attrs, self.cur))

        def handle_endtag(self, tag):
            n = self.cur
            while n is not None and n.tag != tag:
                n = n.parent
            if n is not None and n.parent is not None:
                self.cur = n.parent

        def handle_data(self, data):
            self.cur.kids.append(data)

    parser = P()
    parser.feed(html)

    def walk(n):
        yield n
        for k in n.kids:
            if isinstance(k, Node):
                yield from walk(k)

    def keys_of(n, own_only=False):
        """Translation keys in document order: attributes first, then the content."""
        out = []
        for v in n.attrs.values():
            out += [k.group(1) for k in KEY.finditer(v or "")]
        if own_only:
            return out
        for k in n.kids:
            if isinstance(k, Node):
                out += keys_of(k)
            else:
                out += [m.group(1) for m in KEY.finditer(k)]
        return out

    def controls(n):
        return sum(1 for x in walk(n) if "formcontrolname" in x.attrs)

    def pick(keys):
        label = hint = None
        for key in keys:
            if text(key) is None:
                continue
            if key.endswith(("-hint", "-tooltip", "-description")):
                hint = hint or text(key)
            elif not label and not SKIP.search(key):
                label = text(key)
                hint = hint or text(key + "-hint") or text(key + "-tooltip")
        return label, hint

    fields, seen = [], set()
    for n in walk(parser.root):
        name = n.attrs.get("formcontrolname")
        if not name or name in seen:
            continue
        seen.add(name)
        label, hint = pick(keys_of(n, own_only=True))
        if not label:
            label, h2 = pick(keys_of(n))
            hint = hint or h2
        up = n.parent
        while not label and up is not None and up.tag != "root" and controls(up) == 1:
            label, h2 = pick(keys_of(up))
            hint = hint or h2
            up = up.parent
        if not hint and up is not None and up.tag != "root" and controls(up) == 1:
            hint = pick(keys_of(up))[1]
        fields.append({"key": name, "label": label or "", "hint": re.sub(r"<[^>]+>", "", hint or "").strip()})
    return fields


def main():
    st = Path(sys.argv[1])
    texts = json.loads((st / "ui-ngx/src/assets/locale/locale.constant-en_US.json").read_text(encoding="utf-8"))
    nodes = registry(st)
    for n in nodes:
        n["fields"] = form_fields(st, n["form"], texts)
        flat = flatten(n["defaults"])
        for f in n["fields"]:
            if f["key"] in flat:
                f["default"] = flat[f["key"]]
            else:
                hit = [v for k, v in flat.items() if k.split(".")[-1] == f["key"]]
                if hit:
                    f["default"] = hit[0]
    version = ""
    m = re.search(r"^## \[(\d[^\]]+)\]", (st / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    if m:
        version = m.group(1)
    (ROOT / "data" / "rule-nodes.json").write_text(json.dumps({"version": version, "nodes": nodes}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(nodes)} nodes, {sum(len(n['fields']) for n in nodes)} form fields, SENTIENT {version}")


if __name__ == "__main__":
    main()
