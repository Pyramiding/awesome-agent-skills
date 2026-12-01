# 从两页 PDF 提取订单表格

在 macOS arm64 上用 Codex 阅读技能，按其中的做法用 ReportLab 生成 PDF，用 pdfplumber 逐页抓取表格。实跑使用 Python 3.12.14、ReportLab 4.4.9、pdfplumber 0.11.9，另用 Poppler 26.11.0 渲染并查看两页。 [Anthropic 的 pdf 技能](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/pdf/SKILL.md)

## 输入

脚本生成两页带文字层的样例 PDF，每页都重复表头。原始记录如下，单价单位为美元。

| 页 | 商品 | 数量 | 单价 |
| --- | --- | ---: | ---: |
| 1 | USB cable | 3 | 12.50 |
| 1 | Notebook | 2 | 8.90 |
| 2 | Sticker pack | 5 | 2.40 |

## 可复制的任务提示

```text
用 pdf 技能和 examples/pdf-table/extract_orders.py 生成并提取两页订单样例。
输出带页码的商品明细、每行小计和总额。核对每页的明细条数及金额，并说明如何识别重复表头。
```

## 实际结果

提取结果包含两页、三条明细。按页读取时校验列名，重复表头只用于确定列。三条小计为 `37.50`、`17.80`、`12.00`，输出的 `total_usd` 为 `67.30`，与照原表手算一致。两页渲染中的列、数值和页码也已核对。

在 Python 3.12 虚拟环境中装好下面两个依赖，从仓库根目录运行，终端会输出逐行 JSON。 [生成与提取脚本](extract_orders.py)

```bash
python -m pip install "reportlab==4.4.9" "pdfplumber==0.11.9"
python -B examples/pdf-table/extract_orders.py
```

想打开这次生成的输入，可加 `--sample-pdf` 并指定一个新路径。

该流程适合同类带文字层和清晰表格线的 PDF。扫描件需要加 OCR，表格布局有变化时可先检查列识别和小计。
