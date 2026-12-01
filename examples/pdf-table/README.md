# 从两页 PDF 提取订单表格

这个案例在 macOS arm64 上用 Codex 参考 `pdf` Skill，先用 ReportLab 生成 PDF，再用 pdfplumber 逐页提取表格。实测使用 Python 3.12.14、ReportLab 4.4.9 和 pdfplumber 0.11.9，另用 Poppler 26.11.0 渲染两页以核对版面。 [使用的 Skill 版本](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/pdf/SKILL.md)

## 输入

脚本用虚构订单生成两页带文字层的 PDF，两页使用相同的表头。下表列出原始明细，单价单位为美元。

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

脚本读取两页，先校验每页列名，再提取共 3 条明细。三条小计分别为 `37.50`、`17.80` 和 `12.00` 美元，`total_usd` 为 `67.30`，与手算结果一致。渲染后逐页核对了列、数值和页码。

## 复跑

在 Python 3.12 虚拟环境中，从仓库根目录运行以下命令。脚本会输出包含页码、小计和总额的 JSON。 [生成与提取脚本](extract_orders.py)

```bash
python -m pip install "reportlab==4.4.9" "pdfplumber==0.11.9"
python -B examples/pdf-table/extract_orders.py
```

要保留生成的 PDF，可以加上 `--sample-pdf`，指定一个尚无文件的路径。

这个流程适合带文字层和清晰表格线的 PDF。处理扫描件时先做 OCR。更换表格版式后，先抽查列名和小计。
