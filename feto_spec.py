"""Python CLI companion for FETO-Spec: Arabic/English notes -> PRD, Stories & Odoo/Jira JSON."""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path


def parse_bullets(notes: str) -> list[str]:
    lines = [re.sub(r"^[\-\*•\d\.\)\s]+", "", ln).strip() for ln in notes.splitlines()]
    return [ln for ln in lines if len(ln) >= 6]


def build_spec(project: str, notes: str) -> dict:
    bullets = parse_bullets(notes)
    is_ar = sum(1 for c in notes if "\u0600" <= c <= "\u06FF") > 10
    tasks = []
    for i, b in enumerate(bullets, start=1):
        low = b.lower()
        area = "QA" if any(k in low for k in ("test", "qa", "اختبار")) else (
            "Frontend" if any(k in low for k in ("ui", "rtl", "واجهة", "عربي", "لوحة", "dashboard", "mobile")) else "Backend"
        )
        prio = "High" if any(k in low for k in ("security", "auth", "real", "لحظ", "أمان", "تنبيه", "alert")) else "Medium"
        tasks.append({"id": f"T-{i:02d}", "title": b, "area": area, "priority": prio, "estimate": "1d"})

    return {
        "project": project,
        "language": "ar" if is_ar else "en",
        "stories": [
            {
                "id": f"US-{i:02d}",
                "requirement": b,
                "acceptance_criteria": [
                    f"Implement & verify: {b}" if not is_ar else f"تنفيذ والتحقق من: {b}",
                    "No console/server errors on happy & negative paths" if not is_ar else "لا توجد أخطاء في المسار الصحيح أو حالات الخطأ",
                ],
            }
            for i, b in enumerate(bullets, start=1)
        ],
        "tasks": tasks,
        "odoo_jsonrpc": {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {
                "service": "object",
                "method": "execute_kw",
                "args": [
                    "<ODOO_DB>",
                    "<UID>",
                    "<API_KEY>",
                    "project.task",
                    "create",
                    [[{"name": f"[{t['id']}] {t['title']}", "description": f"Project: {project} | Area: {t['area']} | Est: {t['estimate']}"} for t in tasks]],
                ],
            },
        },
    }


def to_csv(spec: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["id", "title", "area", "priority", "estimate"])
    for t in spec["tasks"]:
        w.writerow([t["id"], t["title"], t["area"], t["priority"], t["estimate"]])
    return buf.getvalue()


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="feto-spec", description="Bilingual (AR/EN) notes -> PRD/Stories/Odoo JSON")
    p.add_argument("--project", default="FETO Project")
    p.add_argument("--input", help="Path to text file with Arabic/English bullets")
    p.add_argument("--text", help="Inline notes text")
    p.add_argument("--format", choices=["json", "csv", "odoo"], default="json")
    args = p.parse_args(argv)
    notes = Path(args.input).read_text(encoding="utf-8") if args.input else (args.text or "- Track orders live\n- Support Arabic RTL")
    spec = build_spec(args.project, notes)
    if args.format == "csv":
        print(to_csv(spec), end="")
    elif args.format == "odoo":
        print(json.dumps(spec["odoo_jsonrpc"], ensure_ascii=False, indent=2))
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
