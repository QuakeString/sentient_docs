#!/usr/bin/env python3
# Copyright © 2016-2025 The SENTIENT Authors
"""Write one page per rule node from data/rule-nodes.json (made by tools/rule_nodes.py).

  tools/rule_node_pages.py

A page holds what the editor itself says about the node: description, outputs,
the fields of its settings form with their defaults, and the stored
configuration. Hand-written explanations and examples live in
data/rule-node-notes/<group>/<slug>.md and are added under "How to use it";
never edit a generated page, edit the notes file and run this again.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "content/docs/user-guide/rule-engine-2-0/nodes"
NOTES = ROOT / "data/rule-node-notes"
SLUG = {"save time series": "save-timeseries", "send slack": "send-to-slack", "AI request": "ai-request",
        "delay (deprecated)": "delay", "microsoft teams": "send-to-microsoft-teams"}
GROUP_TITLE = {"filter": "Filter", "enrichment": "Enrichment", "transformation": "Transformation",
               "action": "Action", "external": "External", "flow": "Flow"}
LABEL = {
    "scriptLang": "Script language", "jsScript": "JavaScript function", "rhaiScript": "Rhai function",
    "alarmDetailsBuildJs": "Alarm details function (JavaScript)", "alarmDetailsBuildRhai": "Alarm details function (Rhai)",
    "fetchTo": "Add the values to", "dataToFetch": "Data to fetch", "attributesControl": "Attributes and latest telemetry to fetch",
    "relationsQuery": "Relations query", "entityType": "Entity type", "relationType": "Relation type", "entityId": "Entity",
    "entityNamePattern": "Name pattern", "customerNamePattern": "Customer title", "credentials": "Credentials",
    "topicPattern": "Topic pattern", "protocolVersion": "Protocol version", "maxPendingMsgs": "Max pending messages",
    "maxRetries": "Max retries", "strategy": "Strategy", "outMsgType": "Output message type", "fetchMode": "Fetch mode",
    "renameIn": "Rename keys in", "advanced": "Advanced settings", "dynamicSeverity": "Use alarm severity pattern",
    "restEndpointUrlPattern": "Endpoint URL pattern", "maxParallelRequestsCount": "Max number of parallel requests",
    "maxInMemoryBufferSizeInKb": "Max response size (in KB)", "ruleChainId": "Rule chain", "keyPattern": "Key pattern",
    "topicArnPattern": "Topic ARN pattern", "queueUrlPattern": "Queue URL pattern", "exchangeNamePattern": "Exchange name pattern",
    "routingKeyPattern": "Routing key pattern", "templateId": "Notification template", "conversationType": "Send to",
    "conversation": "Conversation", "smsProviderConfiguration": "SMS provider settings", "operation": "Operation",
    "addToBody": "Add to message", "addToMetadata": "Add to metadata",
    "addMetadataKeyValuesAsKafkaHeaders": "Add message metadata key-value pairs to Kafka record headers",
    "useMetadataPeriodInSecondsPatterns": "Use period in seconds pattern", "periodInSecondsPattern": "Period in seconds pattern",
    "minInsideDuration": "Minimal inside duration", "minInsideDurationTimeUnit": "Minimal inside duration time unit",
    "minOutsideDuration": "Minimal outside duration", "minOutsideDurationTimeUnit": "Minimal outside duration time unit",
}
FIX = {"isAdvanced": "Processing settings: Basic or Advanced"}
ACRONYM = {"rest api": "REST API", "rest": "REST", "mqtt": "MQTT", "rpc": "RPC", "gps": "GPS", "aws": "AWS", "sns": "SNS",
           "sqs": "SQS", "sms": "SMS", "ai": "AI", "gcp": "GCP", "pubsub": "Pub/Sub", "kafka": "Kafka", "rabbitmq": "RabbitMQ",
           "azure iot hub": "Azure IoT Hub", "slack": "Slack", "microsoft teams": "Microsoft Teams", "lambda": "Lambda",
           "json": "JSON", "iot": "IoT", "sql": "SQL"}
CODE_KEYS = {"jsScript", "rhaiScript", "alarmDetailsBuildJs", "alarmDetailsBuildRhai", "tbelScript", "alarmDetailsBuildTbel"}


def slug(name):
    return SLUG.get(name) or re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def human(key):
    return re.sub(r"([a-z])([A-Z])", r"\1 \2", key).replace("_", " ").capitalize()


def sentence(t):
    t = re.sub(r"<[^>]+>", " ", t or "")
    t = re.sub(r"\s+", " ", t).strip()
    t = t.replace("JS script", "JavaScript script").replace("timeseries", "time series")
    if t and t[-1] not in ".!?":
        t += "."
    return t


def cell(v):
    if v is None or v == "" or v == [] or v == {}:
        return "empty"
    if isinstance(v, bool):
        return "on" if v else "off"
    if isinstance(v, (list, dict)):
        v = json.dumps(v, ensure_ascii=False)
    v = str(v)
    if len(v) > 60 or "\n" in v:
        return "see below"
    return "`" + v.replace("|", "\\|") + "`"


def page(n, version, aliases=""):
    name, group = n["name"], n["group"]
    title = name[0].upper() + name[1:]
    for a, b in ACRONYM.items():
        title = re.sub(rf"\b{a}\b", b, title, flags=re.I)
    desc = sentence(n["description"])
    out = ["+++", f'title = "{title}"', f'description = "{desc.replace(chr(34), chr(39))}"', *([aliases] if aliases else []), "",
           "[extra]", 'status = "checked"', f'checked = "{version}"', "generated = true", "+++"]
    kind = GROUP_TITLE[group].lower()
    out.append(f"The **{name}** node is {'an' if kind[0] in 'aeiou' else 'a'} {kind} node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). {desc}")
    details = sentence(n["details"])
    if details and details.lower() != desc.lower():
        out += ["", details]
    notes = NOTES / group / (slug(name) + ".md")
    if notes.exists():
        out += ["", "## How to use it", "", notes.read_text(encoding="utf-8").strip()]
    out += ["", "## Outputs", ""]
    if n["outputs"]:
        out.append("The node sends the message on through one of these outputs:")
        out.append("")
        out += [f"- **{o}**" for o in n["outputs"]]
    if n["custom_outputs"]:
        out += ["", "You can also name your own outputs on this node: type a new name when you draw the link to the next node."]
    if not n["outputs"] and not n["custom_outputs"]:
        out.append("This node has no outputs: the message ends here.")
    out += ["", "## Settings", ""]
    fields = [f for f in n["fields"] if f["key"] not in ("tbelScript",)]
    if fields:
        out += ["| Setting | Default | Notes |", "|---|---|---|"]
        for f in fields:
            label = FIX.get(f["key"]) or f["label"] or LABEL.get(f["key"]) or human(f["key"])
            hint = sentence(f["hint"]).replace("|", "\\|").replace("&#123;", "{").replace("&#125;", "}")
            hint = re.sub(r"\$\{(\w+)\}", r"`${\1}`", hint)
            hint = re.sub(r"\$\[(\w+)\]", r"`$[\1]`", hint)
            out.append(f"| **{label}** | {cell(f.get('default')) if 'default' in f else ''} | {hint} |")
        out += ["", "Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node."]
    else:
        out.append("This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.")
    d = n["defaults"]
    if isinstance(d, dict) and d:
        d = {k: v for k, v in d.items() if "tbel" not in k.lower()}
        out += ["", "## Stored configuration", "",
                "This is how a new node of this kind is stored in an exported rule chain file:", "",
                "```json", json.dumps(d, indent=2, ensure_ascii=False), "```"]
    out += ["", f"Related: [{GROUP_TITLE[group]} nodes](/docs/user-guide/rule-engine-2-0/nodes/{group}/), "
            "[All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)", ""]
    return "\n".join(out)


def main():
    data = json.loads((ROOT / "data/rule-nodes.json").read_text(encoding="utf-8"))
    version, seen, written = data["version"], set(), 0
    for n in data["nodes"]:
        key = (n["group"], slug(n["name"]))
        if key in seen:      # the same node registered twice (checkpoint)
            continue
        seen.add(key)
        f = BASE / n["group"] / (key[1] + ".md")
        old = re.search(r"^aliases = .*$", f.read_text(encoding="utf-8"), re.M) if f.exists() else None
        f.write_text(page(n, version, old.group(0) if old else ""), encoding="utf-8")
        written += 1
    stale = [f for g in GROUP_TITLE for f in (BASE / g).glob("*.md") if f.name != "_index.md" and (g, f.stem) not in seen]
    print(f"wrote {written} node pages")
    for f in stale:
        print("  no such node any more:", f.relative_to(ROOT))


if __name__ == "__main__":
    main()
