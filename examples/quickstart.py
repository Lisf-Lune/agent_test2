"""快速开始：把 examples/products.csv 导出为 report.md。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from prodkit import export_to_markdown  # noqa: E402

DATA = Path(__file__).resolve().parent / "products.csv"

if __name__ == "__main__":
    out = export_to_markdown(DATA, "report.md")
    print(f"已导出: {out}")
