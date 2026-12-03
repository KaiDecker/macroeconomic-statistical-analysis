# 宏观经济统计分析

[English](README.md)

北京林业大学经济管理学院《宏观经济统计分析》课程的个人学习资料，授课教师为**张颖**。讲义与作业均采用 LaTeX 排版。

## 资料目录

| 资料 | 内容 | PDF | LaTeX |
| --- | --- | --- | --- |
| [课程讲义](lecture/README.md) | 第二章至第八章，附校订说明和待核事项 | [阅读版](lecture/main.pdf) | [源码](lecture/main.tex) |
| [第一次作业](homework/README.md) | 我国木材供需平衡的实物量分析与调控对策 | [阅读版](homework/01-timber-supply-demand/main.pdf) | [源码](homework/01-timber-supply-demand/main.tex) |
| [第二次作业](homework/README.md) | 2000—2025年我国林业优化投资率测算 | [阅读版](homework/02-forestry-investment-rate/main.pdf) | [源码](homework/02-forestry-investment-rate/main.tex) |

## 课程内容

| 章节 | 要点 |
| --- | --- |
| [第二章 社会总供求均衡统计分析](lecture/chapters/chapter_02.tex) | 总供求的统计模式、直接测算、趋势与形成因素 |
| [第三章 国民收入分配统计分析](lecture/chapters/chapter_03.tex) | 国民收入分配理论、分配格局与个人收入差距 |
| [第四章 消费需求统计分析](lecture/chapters/chapter_04.tex) | 消费理论、消费结构变动与经济增长 |
| [第五章 投资需求统计分析](lecture/chapters/chapter_05.tex) | 投资结构、投资规模、投资率与周期波动 |
| [第六章 产业结构变动统计分析](lecture/chapters/chapter_06.tex) | 工业化理论、中国工业化统计、产业结构成长与产业政策 |
| [第七章 经济增长统计分析](lecture/chapters/chapter_07.tex) | 增长理论、均衡增长、增长因素核算与适度增长 |
| [第八章 宏观经济效益统计分析](lecture/chapters/chapter_08.tex) | 经济效益指标、综合评价与效益管理 |

## 仓库结构

```text
.
├── lecture/
│   ├── main.tex
│   ├── main.pdf
│   └── chapters/
├── homework/
│   ├── 01-timber-supply-demand/
│   └── 02-forestry-investment-rate/
├── CONTRIBUTING.md / CONTRIBUTING.zh-CN.md
├── LICENSE
└── README.md / README.zh-CN.md
```

每次作业的目录均包含 `main.tex` 和对应的 `main.pdf`。

## 编译

安装包含 XeLaTeX、`latexmk` 和 CTeX 的 TeX Live，在 `lecture/` 或对应作业的子目录中运行下列命令。第二次作业目录还包括测算数据、图表及 Python 复算脚本。

```shell
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

## 资料来源与统计口径

讲义按课程课件第二章至第八章整理。校订清单记录相关课件页码、原文和校订依据。原始课件 PDF 和文字提取稿保留在本地供核对。[校订清单](lecture/校订清单.md)

第一次作业将不同木材产品统一折算为原木材积。第二次作业将 2025 年的协调投资率作为模型外推值，并比较不同估计样本对结果的影响。数据来源与指标定义见各篇作业。[作业目录](homework/README.md)

## 参与整理

修正讲义或作业时，请注明文件、章节或题号，以及建议改法、资料来源或计算过程。[参与整理说明](CONTRIBUTING.zh-CN.md)

## 许可证

仓库作者有权授权的原创内容采用知识共享署名 4.0 国际许可协议（CC BY 4.0）。分享或改编时，请署名 KaiDecker，链接至本仓库和许可证，并注明修改情况。第三方课程资料、图示、引文和数据仍适用各自的权利条款。[许可证全文](LICENSE)
