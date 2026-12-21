import ast,hashlib,json,os
from pathlib import Path
import numpy as np
import nbformat
from scipy.stats import norm
from scipy.interpolate import UnivariateSpline
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from quanttoolbox.stats import dose_response
from quanttoolbox.linalg.special_matrices import xpnd
from quanttoolbox.spline.spline import fit_smoothing_spline, evaluate_spline
from csaps import csaps

root=Path('/Users/lucasmorin/Desktop/hsf_project/hsf-notebooks')
backup=Path('/var/folders/lq/8xd90y0903s8dnqfzvk2d9c40000gn/T/hsf-replacements-20261220-to_30z0j/hsf-notebooks')
out=root/'reports/replacements-2026-12-20';out.mkdir(parents=True,exist_ok=True)
report={'dose_response':[],'xpnd':[],'least_squares':[],'splines':[],'inputs':[]}
old=nbformat.read(next((backup/'notebooks/hsf').glob('05e*')),as_version=4)
ns={'np':np,'norm':norm};exec(old.cells[3].source,ns)
x=np.geomspace(.01,100,1000)
for name in ['drc_log_logistic','drc_log_normal','drc_weibull2','drc_hormetic1','drc_hormetic2']:
 for slope in [-3.5,3.5]:
  args=[x,20,slope,0,5]
  if name.startswith('drc_hormetic'):args.append(.2)
  if name.endswith('hormetic2'):args.append(.4)
  a=ns[name](*args);b=getattr(dose_response,name)(*args)
  assert np.allclose(a,b,rtol=1e-13,atol=1e-13)
  report['dose_response'].append({'function':name,'slope':slope,'max_abs_gap':float(np.max(np.abs(a-b)))})
old=nbformat.read(next((backup/'notebooks/hsf').glob('11abc*')),as_version=4)
node=next(n for n in ast.parse(old.cells[3].source).body if isinstance(n,ast.FunctionDef) and n.name=='xpnd')
ns={'np':np};exec(compile(ast.Module(body=[node],type_ignores=[]),'old_xpnd','exec'),ns)
for n in [1,2,3,8]:
 v=np.arange(n*(n+1)//2,dtype=float)
 assert np.array_equal(ns['xpnd'](v,n),xpnd(v,method='r'))
 report['xpnd'].append({'n':n,'exact':True})
# Full-rank calendar-year and centered designs retain fitted values without normal equations.
t=np.arange(2007,2021,dtype=float);y=np.array([57.8,58.4,57.9,55.1,51.6,48.3,47.1,46.1,44.4,42.7,41.4,40.2,41.9,45.0])
for origin in [0,2007,2020]:
 x=np.column_stack([np.ones(len(t)),t-origin]);old_b=np.linalg.inv(x.T@x)@(x.T@y);new_b=np.linalg.lstsq(x,y,rcond=None)[0]
 gap=float(np.max(np.abs(x@old_b-x@new_b))); assert gap<1e-7
 report['least_squares'].append({'origin':origin,'fitted_max_abs_gap':gap})

os.chdir(root/'notebooks/hsf')
plt.show=lambda:plt.close('all')
for pat,indices,helper_idx in [('11hi*',[1,13,15,17],13),('11l*',[1,3,5,10],1)]:
 p=next(Path('.').glob(pat));nb=nbformat.read(p,as_version=4);ns={};counter=[0]
 for i in indices:
  exec(nb.cells[i].source,ns)
  if i==helper_idx:
   real=ns['smoothing_spline_curve']
   def audit_curve(x_fit,y_fit,x_grid,p,scale=1.0,*,_real=real,_name=p.name,_counter=counter):
    xx,yy=ns['packr'](x_fit,y_fit);grid=np.asarray(x_grid,dtype=float)
    new=_real(x_fit,y_fit,x_grid,p,scale)
    s=.1*len(xx)*np.var(yy)*(1-p)
    old=scale*UnivariateSpline(xx,yy,k=3,s=s)(grid)
    old=np.where(grid>xx[-1],np.nan,old)
    assert np.array_equal(np.isnan(old),np.isnan(new))
    inside=(grid>=xx[0])&(grid<=xx[-1]);oracle=scale*evaluate_spline(fit_smoothing_spline(xx,yy,p=p),grid[inside])
    assert np.allclose(new[inside],oracle,rtol=1e-8,atol=1e-8)
    valid=np.isfinite(new)&np.isfinite(old)
    row={'notebook':_name,'call':_counter[0],'p':p,'scale':scale,'input_points':len(xx),'valid_grid_points':int(valid.sum()),'masked_grid_points':int(np.isnan(new).sum()),'max_abs_curve_change':float(np.max(np.abs(new[valid]-old[valid]))),'max_abs_package_gap_in_domain':float(np.max(np.abs(new[inside]-oracle)))}
    report['splines'].append(row)
    if _counter[0]==0:
     fig,ax=plt.subplots(figsize=(7,4));ax.plot(xx,scale*yy,'o',label='Supplied observations',markersize=3)
     ax.plot(grid,old,'--',label='Previous residual-target approximation');ax.plot(grid,new,label='csaps p = '+str(p))
     ax.set(xlabel='Year',ylabel='Tracking error (bps)',title=_name.split('_')[0]+': corrected smoothing convention');ax.legend(fontsize=8);fig.tight_layout();fig.savefig(out/(_name.split('_')[0]+'-smoothing-comparison.png'),dpi=120);plt.close(fig)
    _counter[0]+=1
    return new
   ns['smoothing_spline_curve']=audit_curve
for pattern in ['chap11_net_zero10a.mat','chap11_net_zero10c.mat','chap11_net_zero_Barahhou*.mat','chap11_net_zero_barahhou9.xlsx','chap11_net_zero_barahhou10.xlsx']:
 for path in sorted((root/'data').glob(pattern)):
  raw=path.read_bytes();report['inputs'].append({'path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
(out/'notebook-delegation-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'dose_checks':len(report['dose_response']),'xpnd_checks':len(report['xpnd']),'spline_calls':len(report['splines']),'max_spline_change':max(v['max_abs_curve_change'] for v in report['splines']),'max_package_gap':max(v['max_abs_package_gap_in_domain'] for v in report['splines'])}))
