"""Refit both equations by sample; hold actual 2024 output fixed for comparison."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import lsq_linear


def calculate_sensitivity(out):
    out = Path(out)
    baseline = json.loads((out / 'results.json').read_text(encoding='utf-8'))
    observations = [r for r in baseline['rows'] if r['year'] <= 2024]
    fixed_lag = next(r['Y'] for r in observations if r['year'] == 2024)
    samples = [
        ('full', observations),
        ('exclude2019', [r for r in observations if r['year'] != 2019]),
        ('through2018', [r for r in observations if r['year'] <= 2018]),
    ]
    results = []
    for name, rows in samples:
        # Filter preconstructed observations, never rebuild lags after removing a year.
        y = np.array([r['Y'] for r in rows], dtype=float)
        inv = np.array([r['I'] for r in rows], dtype=float)
        lag = np.array([r['lag'] for r in rows], dtype=float)
        fits = []
        for x in (y - inv, inv):
            X = np.column_stack([np.ones(len(rows)), x / 10000, lag / 10000])
            fit = lsq_linear(X, y / 10000,
                             bounds=([-np.inf, 0, 0], [np.inf, np.inf, 1 - 1e-8]),
                             tol=1e-14, max_iter=1000)
            assert fit.success
            fits.append((fit.x * [10000, 1, 1]).tolist())
        ac, bc, lc = fits[0]
        ai, bi, li = fits[1]
        D = bc + bi - bc * bi
        assert abs(D) > 1e-10
        A, B = ac + lc * fixed_lag, ai + li * fixed_lag
        ys = (bi * A + bc * B) / D
        ins = (A + (bc - 1) * B) / D
        cs = ys - ins
        assert ys > 0 and 0 < ins < ys
        assert np.isclose(ys, ac + bc * cs + lc * fixed_lag, rtol=1e-11)
        assert np.isclose(ys, ai + bi * ins + li * fixed_lag, rtol=1e-11)
        results.append(dict(sample=name, n=len(rows), years=[r['year'] for r in rows],
                            lag_by_year={r['year']: r['lag'] for r in rows},
                            noninvestment_params=fits[0], investment_params=fits[1],
                            fixed_Y2024=fixed_lag, D=D, Ystar2025=ys, Istar2025=ins,
                            rate2025=100 * ins / ys))
    assert [r['n'] for r in results] == [25, 24, 19]
    assert results[1]['lag_by_year'][2020] == next(
        r['Y'] for r in observations if r['year'] == 2019)
    for j, key in enumerate(('noninvestment_params', 'investment_params')):
        np.testing.assert_allclose(results[0][key], baseline['fits'][j]['params'], rtol=1e-10, atol=1e-10)
    np.testing.assert_allclose(results[0]['rate2025'], baseline['rows'][-1]['model_rate'], rtol=1e-11)
    for r in results:
        r['difference_pp'] = r['rate2025'] - results[0]['rate2025']
    (out / 'sensitivity_results.json').write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
    lines = ['样本量 & ' + ' & '.join(str(r['n']) for r in results) + r' \\']
    for label, key, idx, decimals in [
        (r'常数项$a_c$（亿元）', 'noninvestment_params', 0, 2),
        (r'当期系数$b_c$', 'noninvestment_params', 1, 6),
        (r'滞后系数$\lambda_c$', 'noninvestment_params', 2, 6),
        (r'常数项$a_i$（亿元）', 'investment_params', 0, 2),
        (r'当期系数$b_i$', 'investment_params', 1, 6),
        (r'滞后系数$\lambda_i$', 'investment_params', 2, 6),
    ]:
        lines.append(label + ' & ' + ' & '.join(
            f"{r[key][idx]:.{decimals}f}" for r in results) + r' \\')
    lines += [r'\midrule',
              r'2025年协调投资率（\%） & ' + ' & '.join(
                  f"{r['rate2025']:.2f}" for r in results) + r' \\',
              '较全样本差异（百分点） & --- & ' + ' & '.join(
                  f"{r['difference_pp']:+.2f}" for r in results[1:]) + r' \\',
              r'\bottomrule']
    (out / 'sensitivity_table.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return results


if __name__ == '__main__':
    print(json.dumps(calculate_sensitivity(Path(__file__).parent), ensure_ascii=False, indent=2))
