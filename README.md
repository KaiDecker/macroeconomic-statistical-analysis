# Macroeconomic Statistical Analysis

[简体中文](README.zh-CN.md)

Student study materials for **Macroeconomic Statistical Analysis** at Beijing Forestry University, taught by **Zhang Ying (张颖)** at the School of Economics and Management. The lecture notes and assignments are in Chinese and typeset with LaTeX.

## Read the materials

| Collection | Contents | PDF | LaTeX |
| --- | --- | --- | --- |
| [Lecture notes](lecture/README.md) | Chapters 2–8, with annotations on corrections and open questions | [Read](lecture/main.pdf) | [Source](lecture/main.tex) |
| [Homework 1](homework/README.md) | China's timber supply and demand balance in physical units | [Read](homework/01-timber-supply-demand/main.pdf) | [Source](homework/01-timber-supply-demand/main.tex) |
| [Homework 2](homework/README.md) | China's forestry investment rate, 2000–2025, using the Koyck model | [Read](homework/02-forestry-investment-rate/main.pdf) | [Source](homework/02-forestry-investment-rate/main.tex) |

## Build

Install TeX Live with XeLaTeX, `latexmk`, and CTeX. Run the command below from `lecture/` or the individual homework directory. Homework 2 also contains the data, figures, and Python scripts used to reproduce the estimates.

```shell
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```
