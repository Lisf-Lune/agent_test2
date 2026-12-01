"""商品数据导出：把商品 CSV / JSON 数据转成 Markdown 报告。"""

from __future__ import annotations

import csv
import json
from pathlib import Path

from .utils.archive import archive_report
from .utils.formatting import escape_cell, format_price


def load_products(path):
    """读取商品数据文件（.csv / .json），返回商品字典列表。"""
    path = Path(path)
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data = data.get("products", [])
        return data
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def export_to_markdown(path, out_path="report.md"):
    """读取商品数据并导出 Markdown 报告，返回输出文件路径。"""
    products = load_products(path)
    if not products:
        raise ValueError(f"没有读取到商品数据: {path}")

    names = list(products[0].keys())
    lines = [
        "# 商品数据报告",
        "",
        "| " + " | ".join(names) + " |",
        "| " + " | ".join("---" for _ in names) + " |",
    ]
    for product in products:
        row = [escape_cell(str(product.get(name, ""))) for name in names]
        lines.append("| " + " | ".join(row) + " |")

    prices = [float(p["price"]) for p in products if p.get("price")]
    stocks = [int(p["stock"]) for p in products if p.get("stock")]
    lines += [
        "",
        "## 汇总",
        "",
        f"- 商品数: {len(products)}",
        f"- 均价: {format_price(sum(prices) / len(prices)) if prices else '-'}",
        f"- 总库存: {sum(stocks) if stocks else '-'}",
    ]
    out = Path(out_path)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    archive_report(out)
    return str(out)
