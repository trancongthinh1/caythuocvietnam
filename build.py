#!/usr/bin/env python3
"""Build index.html from src/template.html and data/du_lieu_cay_thuoc.json.

Usage (from the repository root):
    python3 scripts/build.py

Only the Python standard library is needed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "src" / "template.html"
DATA = ROOT / "data" / "du_lieu_cay_thuoc.json"
OUT = ROOT / "index.html"

CATS = [
    "Tiêu hóa", "Ho, hô hấp", "Cảm, sốt", "Xương khớp", "Da liễu", "Gan, mật",
    "Tiết niệu", "Phụ khoa", "Tim mạch, máu", "Thần kinh, giấc ngủ", "Vết thương, rắn cắn",
]
KEYS = ["id", "tap", "ten", "latin", "ten_khac", "ho", "bo_phan", "tinh_vi",
        "cong_dung", "chu_y", "nhom", "tom_tat"]


def main():
    template = TEMPLATE.read_text(encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))

    ids = [e["id"] for e in data]
    if len(ids) != len(set(ids)):
        raise SystemExit("Lỗi: có id bị trùng trong dữ liệu.")
    for e in data:
        for k in ("ten", "latin", "cong_dung"):
            if not isinstance(e.get(k, ""), str):
                raise SystemExit(f"Lỗi: trường {k} của {e.get('id')} không phải chuỗi.")
        bad = [g for g in e.get("nhom", []) if g not in CATS]
        if bad:
            raise SystemExit(f"Lỗi: {e['id']} có nhóm không hợp lệ: {bad}")

    slim = [{k: e.get(k, "") for k in KEYS} for e in data]
    js = json.dumps(slim, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    if "__DATA__" not in template or "__CATS__" not in template:
        raise SystemExit("Lỗi: template thiếu __DATA__ hoặc __CATS__.")
    html = template.replace("__DATA__", js, 1).replace("__CATS__", json.dumps(CATS, ensure_ascii=False), 1)
    OUT.write_text(html, encoding="utf-8")
    print(f"Đã tạo {OUT.name}: {len(data)} mục, {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
