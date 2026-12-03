# 宏观经济统计分析

[English](README.md)

北京林业大学经济管理学院《宏观经济统计分析》课程的个人学习资料，授课教师为**张颖**。讲义与作业均采用 LaTeX 排版。

## 资料目录

| 资料 | 内容 | PDF | LaTeX |
| --- | --- | --- | --- |
| [课程讲义](lecture/README.md) | 第二章至第八章，附校订说明和待核事项 | [阅读版](lecture/main.pdf) | [源码](lecture/main.tex) |
| [第一次作业](homework/README.md) | 我国木材供需平衡的实物量分析与调控对策 | [阅读版](homework/01-timber-supply-demand/main.pdf) | [源码](homework/01-timber-supply-demand/main.tex) |
| [第二次作业](homework/README.md) | 2000—2025年我国林业优化投资率测算 | [阅读版](homework/02-forestry-investment-rate/main.pdf) | [源码](homework/02-forestry-investment-rate/main.tex) |

## 编译

安装包含 XeLaTeX、`latexmk` 和 CTeX 的 TeX Live，在 `lecture/` 或对应作业的子目录中运行下列命令。第二次作业目录还包括测算数据、图表及 Python 复算脚本。

```shell
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```
