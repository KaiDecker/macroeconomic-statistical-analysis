# 参与整理

[English](CONTRIBUTING.md)

报告错误时，请注明文件路径、章节或题号，列出原文或原结果，并提供建议改法及其来源或计算过程。

- 校订讲义时，记录课件页码和修改依据。资料尚无法判定的差异，沿用讲义中的待核标注。
- 修改作业数据或结果时，说明来源、单位、年份范围和估计设定，并按需要同步更新相关表格、图示及复算文件。
- 同步维护中英文仓库说明。修改文档后，在对应目录运行 `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`，检查受影响的页面，再将阅读版 PDF 与源码一并更新。

提交信息采用英文 Conventional Commits 格式，例如 `docs: clarify chapter coverage` 或 `fix: correct an investment-rate calculation`。[许可条款](LICENSE)
