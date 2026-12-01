"""exporter 基础功能测试（无网络依赖，可离线运行）。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from prodkit import export_to_markdown, load_products  # noqa: E402

CSV_DATA = "name,price,stock\n无线降噪耳机,499,120\n蓝牙音箱,199,80\n"


def test_load_products_csv(tmp_path):
    csv_file = tmp_path / "products.csv"
    csv_file.write_text(CSV_DATA, encoding="utf-8")
    products = load_products(csv_file)
    assert len(products) == 2
    assert products[0]["name"] == "无线降噪耳机"


def test_export_to_markdown(tmp_path):
    csv_file = tmp_path / "products.csv"
    csv_file.write_text(CSV_DATA, encoding="utf-8")
    out_file = tmp_path / "report.md"
    result = export_to_markdown(csv_file, out_file)
    text = out_file.read_text(encoding="utf-8")
    assert result == str(out_file)
    assert "| 无线降噪耳机 | 499 | 120 |" in text
    assert "商品数: 2" in text
