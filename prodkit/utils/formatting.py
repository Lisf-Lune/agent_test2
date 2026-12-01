"""输出格式化工具。"""

from __future__ import annotations


def format_price(value: float) -> str:
    """把价格格式化为两位小数的字符串。"""
    return f"{value:.2f}"


def escape_cell(text: str) -> str:
    """转义 Markdown 表格单元格里的竖线。"""
    return text.replace("|", "\\|")
