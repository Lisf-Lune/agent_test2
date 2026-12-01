# prodkit

商品数据导出工具：把商品 CSV / JSON 数据一键转成 Markdown 报告，用于选品汇总、周报和数据核对。

## 特性

- 支持 CSV / JSON 两种商品数据格式
- 自动生成 Markdown 表格与汇总统计（均价 / 总库存）
- 零第三方依赖，Python 3.9+ 开箱即用

## 安装

```bash
git clone <仓库地址> prodkit && cd prodkit
pip install -e .
```

或使用 Makefile：

```bash
make setup
```

## 快速开始

```bash
python examples/quickstart.py
```

会把 `examples/products.csv` 导出为当前目录的 `report.md`。

## API

### `export_to_markdown(path, out_path="report.md")`

读取商品数据并导出 Markdown 报告，返回输出文件路径。

```python
from prodkit import export_to_markdown

export_to_markdown("examples/products.csv", "report.md")
```

### `load_products(path)`

读取 `.csv` / `.json` 商品数据文件，返回商品字典列表。

## 运行测试

```bash
make test
```

## 目录结构

```
prodkit/
├── prodkit/            # 库源码
│   ├── exporter.py     # 导出主逻辑
│   └── utils/          # 格式化与归档工具
├── examples/           # 示例数据与快速开始脚本
└── tests/              # 单元测试
```

## 许可

内部工具，仅限团队使用。
