"""Render the existing results with the same text fonts as main.tex."""
from pathlib import Path
import json
import subprocess
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager


def tex_font(filename):
    path = subprocess.check_output(['kpsewhich', filename], text=True).strip()
    if not path or not Path(path).is_file():
        raise FileNotFoundError(f'TeX font not found: {filename}')
    font_manager.fontManager.addfont(path)
    return font_manager.FontProperties(fname=path).get_name()


def draw_rates(rows, out):
    latin = tex_font('lmroman10-regular.otf')
    chinese = tex_font('FandolSong-Regular.otf')
    plt.rcParams.update({
        'font.family': [latin, chinese], 'font.size': 10,
        'axes.unicode_minus': False, 'axes.spines.top': False,
        'axes.spines.right': False, 'pdf.fonttype': 3,
    })
    years = [r['year'] for r in rows[:-1]]
    fig, ax = plt.subplots(figsize=(7.1, 3.7), layout='constrained')
    ax.plot(years, [r['actual_rate'] for r in rows[:-1]], color='#176b8c',
            lw=1.8, marker='o', ms=3.5, label='实际投入产出比 I/Y')
    ax.plot(years, [r['model_rate'] for r in rows[:-1]], color='#b45d2f',
            lw=1.8, marker='s', ms=3.2, label='模型协调投资率 r*')
    ax.plot([2024, 2025], [r['model_rate'] for r in rows[-2:]],
            color='#b45d2f', lw=1.8, ls='--')
    ax.scatter([2025], [rows[-1]['model_rate']], color='#b45d2f',
               marker='s', s=28, zorder=3)
    ax.annotate('2025年模型外推\n约5.13%', xy=(2025, rows[-1]['model_rate']),
                xytext=(2021.3, 7.3), fontsize=9,
                arrowprops=dict(arrowstyle='-', color='#b45d2f'), color='#8d4724')
    ax.set(xlim=(1999.5, 2025.7), ylim=(0, 16), ylabel='比率（%）', xlabel='年份',
           xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=list(range(0, 17, 2)))
    ax.grid(axis='y', color='#e4e6e8', lw=.6)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc='upper right', fontsize=9)
    fig.savefig(out/'figures'/'investment_rates.pdf')
    fig.savefig(out/'figures'/'investment_rates.png', dpi=260)
    plt.close(fig)
    print(f'Figure fonts: {latin}; {chinese}')


if __name__ == '__main__':
    out = Path(__file__).parent
    rows = json.loads((out/'results.json').read_text(encoding='utf-8'))['rows']
    draw_rates(rows, out)
