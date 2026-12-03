from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import lsq_linear
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding='utf-8')
OUT = Path(__file__).parent
(OUT / 'figures').mkdir(exist_ok=True)

# Units: 100 million CNY. Sources and published precision are recorded in the report.
Y = {1999:3187.7,2000:3555.47,2001:4090.48,2002:4634.24,2003:5860.33,
     2004:6892.21,2005:8458.74,2006:10652.22,2007:12533.42,2008:14406.41,
     2009:17493.73,2010:22779,2011:30597,2012:39500,2013:47300,2014:54000,
     2015:59400,2016:64900,2017:71300,2018:76300,2019:80751,
     2020:81719.1418,2021:87349.1908,2022:90718.6591,2023:97151.5365,
     2024:104961.9651}
I_wanyuan = [1677712,2095636,3152374,4072782,4118669,4593443,4957918,
             6457517,9872422,13513349,15533217,26326068,33420880,37822690,
             43255140,42901420,45095738,48002639,48171343,45255868,47168172,
             41699834,36616472,36420590,38975798]
I = dict(zip(range(2000,2025),np.array(I_wanyuan)/10000))
years = np.arange(2000,2025)
y = np.array([Y[t] for t in years])
lag = np.array([Y[t-1] for t in years])
inv = np.array([I[t] for t in years])
c = y-inv
fits=[]
for x in [c,inv]:
    X=np.column_stack([np.ones(len(years)),x/10000,lag/10000])
    ols=np.linalg.lstsq(X,y/10000,rcond=None)[0]
    fit=lsq_linear(X,y/10000,bounds=([-np.inf,0,0],[np.inf,np.inf,1-1e-8]),
                   tol=1e-14,max_iter=1000)
    assert fit.success
    residual=y-X@fit.x*10000
    p=fit.x*np.array([10000,1,1])
    fits.append(dict(params=p.tolist(),ols=(ols*[10000,1,1]).tolist(),
                     r2=float(1-sum(residual**2)/sum((y-y.mean())**2)),
                     dw=float(sum(np.diff(residual)**2)/sum(residual**2))))
ac,bc,lc=fits[0]['params'];ai,bi,li=fits[1]['params']
D=bc+bi-bc*bi
assert D>0
p0=ac+(bc-1)*ai;p1=lc+(bc-1)*li
q0=bi*ac+bc*ai;q1=bi*lc+bc*li
rows=[]
for t in range(2000,2026):
    L=Y[t-1];A=ac+lc*L;B=ai+li*L
    ys=(bi*A+bc*B)/D;is_=(A+(bc-1)*B)/D;cs=ys-is_;rate=is_/ys
    assert np.isclose(ys,ac+bc*cs+lc*L,rtol=1e-11)
    assert np.isclose(ys,ai+bi*is_+li*L,rtol=1e-11)
    assert 0<rate<1
    rows.append(dict(year=t,Y=Y.get(t),I=I.get(t),lag=L,Ystar=ys,Istar=is_,
                     model_rate=100*rate,actual_rate=100*I[t]/Y[t] if t in I else None))

(OUT/'results.json').write_text(json.dumps(dict(fits=fits,D=D,p0=p0,p1=p1,q0=q0,q1=q1,
                asymptotic_rate=100*p1/q1,rows=rows),ensure_ascii=False,indent=2),encoding='utf-8')

from render_figure import draw_rates
draw_rates(rows, OUT)

table=[]
for r in rows:
    t=r['year']
    if t==2025:
        table.append(f"{t} & 约110000 & 未获同口径值 & --- & {r['model_rate']:.2f} & 模型外推 \\\\")
    else:
        ytext=f"{r['Y']:.2f}" if t not in range(2012,2019) else f"约{r['Y']:.0f}"
        table.append(f"{t} & {ytext} & {r['I']:.2f} & {r['actual_rate']:.2f} & {r['model_rate']:.2f} & 样本内测算 \\\\")
(OUT/'annual_table.tex').write_text('\n'.join(table)+'\n\\bottomrule\n',encoding='utf-8')

macros = {
    'Ac':f'{ac:.4f}','Bc':f'{bc:.6f}','Ai':f'{ai:.4f}','Bi':f'{bi:.6f}','Li':f'{li:.6f}',
    'Pzero':f'{p0:.6f}','Pone':f'{p1:.8f}','Qzero':f'{q0:.6f}','Qone':f'{q1:.8f}',
    'Rc':f"{fits[0]['r2']:.6f}",'Ri':f"{fits[1]['r2']:.6f}",
    'Dwc':f"{fits[0]['dw']:.3f}",'Dwi':f"{fits[1]['dw']:.3f}",
    'OlsLc':f"{fits[0]['ols'][2]:.6f}",'RateTwentyFive':f"{rows[-1]['model_rate']:.2f}",
    'IstarTwentyFive':f"{rows[-1]['Istar']:.2f}",'YstarTwentyFive':f"{rows[-1]['Ystar']:.2f}",
    'ActualTwentyFour':f"{rows[-2]['actual_rate']:.2f}",
    'Asymptotic':f'{100*p1/q1:.2f}'}
(OUT/'numbers.tex').write_text('\n'.join('\\newcommand{\\'+k+'}{'+v+'}' for k,v in macros.items()),encoding='utf-8')
from sensitivity import calculate_sensitivity
calculate_sensitivity(OUT)
print(json.dumps(dict(fits=fits,rate2025=rows[-1]['model_rate'],Istar2025=rows[-1]['Istar'],
                     Ystar2025=rows[-1]['Ystar'],output=str(OUT)),ensure_ascii=False,indent=2))
