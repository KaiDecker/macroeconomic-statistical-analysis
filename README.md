# Macroeconomic Statistical Analysis

[简体中文](README.zh-CN.md)

Student study materials for **Macroeconomic Statistical Analysis** at Beijing Forestry University, taught by **Zhang Ying** at the School of Economics and Management. The lecture notes and assignments are in Chinese and typeset with LaTeX.

## Read the materials

| Collection | Contents | PDF | LaTeX |
| --- | --- | --- | --- |
| [Lecture notes](lecture/README.md) | Chapters 2–8, with annotations on corrections and open questions | [Read](lecture/main.pdf) | [Source](lecture/main.tex) |
| [Homework 1](homework/README.md) | China's timber supply and demand balance in physical units | [Read](homework/01-timber-supply-demand/main.pdf) | [Source](homework/01-timber-supply-demand/main.tex) |
| [Homework 2](homework/README.md) | China's forestry investment rate, 2000–2025, using the Koyck model | [Read](homework/02-forestry-investment-rate/main.pdf) | [Source](homework/02-forestry-investment-rate/main.tex) |

## Course coverage

| Chapter | Topics |
| --- | --- |
| [2. Aggregate supply and demand](lecture/chapters/chapter_02.tex) | Statistical frameworks, direct measurement, trends, and the determinants of supply and demand |
| [3. National income distribution](lecture/chapters/chapter_03.tex) | Distribution theory, patterns of distribution, and personal income inequality |
| [4. Consumer demand](lecture/chapters/chapter_04.tex) | Consumption theory, changes in consumption patterns, and economic growth |
| [5. Investment demand](lecture/chapters/chapter_05.tex) | Investment structure, scale, rates, and cyclical fluctuations |
| [6. Changes in industrial structure](lecture/chapters/chapter_06.tex) | Industrialization, China's industrial statistics, structural growth, and industrial policy |
| [7. Economic growth](lecture/chapters/chapter_07.tex) | Growth theory, balanced growth, growth accounting, and appropriate growth rates |
| [8. Macroeconomic efficiency](lecture/chapters/chapter_08.tex) | Efficiency indicators, composite evaluation, and management |

## Repository layout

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

Each homework directory contains a `main.tex` and the corresponding `main.pdf`.

## Build

Install TeX Live with XeLaTeX, `latexmk`, and CTeX. Run the command below from `lecture/` or the individual homework directory. Homework 2 also contains the data, figures, and Python scripts used to reproduce the estimates.

```shell
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

## Sources and conventions

The notes follow the course slides for Chapters 2–8. The correction log records the slide page, the original wording, and the reason for each correction where available. The original slide PDFs and text extracts are kept locally for comparison. [Correction log](lecture/校订清单.md)

Homework 1 uses roundwood equivalents to compare quantities across products. Homework 2 reports the 2025 rate as a model extrapolation and documents how the estimate changes with the estimation sample. See the assignments for data sources and definitions. [Homework index](homework/README.md)

## Contributing

For corrections to the lecture notes or assignments, include the file, section or question number, and the correction with its source or calculation. [Contribution guide](CONTRIBUTING.md)

## License

Original contributions that the repository author has authority to license are available under Creative Commons Attribution 4.0 International (CC BY 4.0). When sharing or adapting those contributions, credit KaiDecker, link to this repository and the license, and indicate any changes. Third-party course material, figures, quotations, and data remain subject to their respective rights. [License text](LICENSE)
