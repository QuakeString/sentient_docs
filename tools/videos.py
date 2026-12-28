#!/usr/bin/env python3
# Copyright © 2016-2025 The SENTIENT Authors
"""Training videos in the docs.

  tools/videos.py data  <video-ids.json> <txt.json> <videos dir>   refresh data/videos.json and the posters
  tools/videos.py place                                           put {{ video(n="…") }} on the mapped pages

data/videos.json is what the `video` and `video_list` shortcodes read. A poster is
the title card of the video (static/images/videos/<n>.webp), so a page shows
something useful with no internet and loads nothing from YouTube until the
reader presses play.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "videos.json"
SERIES = {
    "1": "Get started", "2": "Connect your equipment", "3": "Dashboards and SCADA screens",
    "4": "Alarms and notifications", "5": "Calculations, rules and analytics",
    "6": "Reports, recipes and schedules", "7": "Asset health", "8": "Administration", "9": "Mobile app and AI",
}
# video -> pages that show it (the first one is the page the video list links to)
PAGES = {
    "1.1": ["getting-started-guides/what-is-sentient"], "1.2": ["installation/windows"],
    "1.3": ["installation/linux", "installation/docker"], "1.4": ["getting-started-guides/first-login"],
    "1.5": ["getting-started-guides/helloworld"], "1.6": ["solution-hub/_index"],
    "2.1": ["iot-gateway/getting-started"], "2.2": ["iot-gateway/key-sheets"], "2.3": ["iot-gateway/config/s7"],
    "2.4": ["iot-gateway/config/modbus"], "2.5": ["iot-gateway/config/opc-ua"], "2.6": ["iot-gateway/config/io-link"],
    "2.7": ["iot-gateway/config/mqtt"], "2.8": ["iot-gateway/rpc-write"], "2.9": ["user-guide/device-profiles"],
    "2.10": ["user-guide/entities-and-relations"],
    "3.1": ["user-guide/dashboards"], "3.2": ["user-guide/ui/aliases"], "3.3": ["user-guide/ui/chart-widget"],
    "3.4": ["user-guide/ui/layouts"], "3.5": ["user-guide/scada/_index"], "3.6": ["user-guide/ui/widget-actions"],
    "3.7": ["dashboards/scada-editor"], "3.8": ["dashboards/sharing"],
    "4.1": ["user-guide/alarm-rules"], "4.2": ["user-guide/alarms"], "4.3": ["user-guide/notifications"],
    "5.1": ["user-guide/calculated-fields/_index"], "5.2": ["user-guide/calculated-fields/time-series-data-aggregation-calculated-field"],
    "5.3": ["user-guide/rule-engine-2-0/overview"], "5.4": ["user-guide/rhai"], "5.5": ["solution-hub/pipelines"],
    "5.6": ["user-guide/integrations/_index"],
    "6.1": ["reports/templates"], "6.2": ["reports/scheduling"], "6.3": ["user-guide/recipes"], "6.4": ["user-guide/scheduler"],
    "7.1": ["asset-health/_index"], "7.2": ["asset-health/machine-setup"], "7.3": ["asset-health/sensors"],
    "7.4": ["asset-health/machine-page"], "7.5": ["asset-health/work-orders"], "7.6": ["asset-health/inspection-routes"],
    "8.1": ["user-guide/ui/users", "administration/roles"], "8.2": ["user-guide/ui/customers"],
    "8.3": ["user-guide/ui/security-settings"], "8.4": ["user-guide/audit-log"], "8.5": ["user-guide/version-control"],
    "8.6": ["installation/licence"], "8.7": ["operations/upgrade", "operations/backup-restore"], "8.8": ["edge/_index"],
    "9.1": ["mobile/_index"], "9.2": ["ai/assistant"], "9.3": ["ai/mcp"],
}


def key(n):
    a, b = n.split(".")
    return int(a), int(b)


def page_file(p):
    return ROOT / "content" / "docs" / (p + ".md")


def page_url(p):
    return "/docs/" + p.replace("/_index", "") + "/"


def data(ids_file, txt_file, vdir):
    ids, txt = json.load(open(ids_file)), json.load(open(txt_file))
    out = []
    posters = ROOT / "static" / "images" / "videos"
    posters.mkdir(parents=True, exist_ok=True)
    for n in sorted(ids, key=key):
        title, desc = txt[n]
        title = re.sub(r"\s*\|\s*SENTIENT IIoT\s*$", "", title)
        summary = desc.split("\n\n")[0].strip()
        chapters = [{"t": m.group(1), "text": m.group(2)} for m in re.finditer(r"^(\d+:\d\d) (.+)$", desc, re.M)]
        folder = next(Path(vdir).glob(n + "-*"))
        mp4 = next(folder.glob("*.mp4"))
        secs = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)]))
        poster = posters / f"{n}.webp"
        if not poster.exists():
            subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", "4", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=1280:-1", "-quality", "82", str(poster)])
        pages = [p for p in PAGES.get(n, []) if page_file(p).exists()]
        out.append({"n": n, "yt": ids[n], "title": title, "summary": summary, "chapters": chapters,
                    "length": f"{int(secs // 60)}:{int(secs % 60):02d}", "series": n.split(".")[0],
                    "series_title": SERIES[n.split(".")[0]], "page": page_url(pages[0]) if pages else ""})
    DATA.write_text(json.dumps({"series": [{"id": k, "title": v} for k, v in SERIES.items()], "videos": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(out)} videos -> {DATA.relative_to(ROOT)}")


def place():
    placed = missing = 0
    for n, pages in PAGES.items():
        for p in pages:
            f = page_file(p)
            if not f.exists():
                print(f"  no page yet for video {n}: {p}")
                missing += 1
                continue
            s = f.read_text(encoding="utf-8")
            tag = '{{ video(n="%s") }}' % n
            if tag in s:
                continue
            head, body = s.split("\n+++\n", 1)
            f.write_text(head + "\n+++\n" + tag + "\n\n" + body.lstrip("\n"), encoding="utf-8")
            placed += 1
    print(f"placed {placed}, pages still to write {missing}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["data"]:
        data(*sys.argv[2:5])
    elif sys.argv[1:2] == ["place"]:
        place()
    else:
        sys.exit(__doc__)
