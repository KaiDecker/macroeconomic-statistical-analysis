# 宏观经济统计分析 LaTeX 工程

本工程将第二章至第八章共 180 页幻灯片改排为 A4 连续排版讲义。所有七章均已收录。正文可编辑，统计表格用 LaTeX 表格环境录入，主要数学公式用数学环境排版，两幅原始图示保留为图片。校订版包含一页独立封面及自动目录。原始 PDF 和文字提取稿存放在本地，供逐页校对。

## 编译方式

推荐安装完整 TeX Live，使用 XeLaTeX。Overleaf 中可上传 ZIP 后，将 Main document 设为 `main.tex`，Compiler 设为 XeLaTeX。工程使用 `ctexbook` 和 TeX Live 自带的 Fandol 字体，无需另行安装字体。命令行在工程根目录执行：

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

也可运行 `latexmk -xelatex main.tex` 或 `bash build.sh`。本校订版已通过 latexmk / XeLaTeX 多轮编译，生成51页 `main.pdf`（独立封面1页、可点击目录2页、正文48页），最终日志未发现编译错误、缺字、横向溢出或 LaTeX 警告。若首次编译未显示目录，请继续编译一次，或使用 `latexmk -xelatex main.tex`；Overleaf 须选择主文件 `main.tex`，不要单独编译章节文件。

## 文件结构

- `main.tex`：主文件、目录及章节载入。
- `preamble.tex`：统一的页面样式、自动编号、中文及数学排版设置。
- `chapters/chapter_02.tex` 至 `chapter_08.tex`：七章可编辑正文。
- `assets/`：正文引用的两幅原始图示。其余统计表裁切图留在本地供校对。
- `source_pdfs/` 和 `source_text/`：用于核对的本地原始 PDF 与逐页文字提取稿。
- `main.pdf`：已编译的阅读版。
- `校订清单.md`：校订项目及对应原课件页码与参考依据。
- `latexmkrc`：自动选择 XeLaTeX 并重复编译至目录和交叉引用稳定。
- `main.toc`：本次编译自动生成的目录辅助文件（非手写，后续编译会重建）。

## 本次校订

以用户认可的增补版为基础，保留独立封面、自动目录、第二至第八章的章节结构及紧凑排版。对可确认的公式、术语、计算和个别原文笔误，在正文对应位置修正，并以蓝色“校订”注明原文及理由；对无法确认正确值的资料矛盾、缺失图式等以棕色“待核”说明，不擅改数据。校订注自动编号，页码指原始课件。本版共有42条标注（35条校订、7条待核），详见 `校订清单.md`。原始 PDF 未修改，前一版本仍可用于对照。

章、节、小节及更低层级标题仍使用 LaTeX 原生计数器管理；第一章未提供，故主文件只初始化一次章计数器。第八章控制体系重复的小标题编号已按自然顺序修正。文档为学习校订版，并非逐字逐符号的原样复制。原始历史数据未系统向外部统计年鉴逐项核验，不能保证课件所有错误已被发现。
