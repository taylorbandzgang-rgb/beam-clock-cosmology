import json,numpy as np,camb
from scipy.optimize import brentq
# Clock exact Eq1, delta0=1e-5 (phase_clock_b_model.py)
d0=1e-5;q=d0*np.sqrt(1+d0)
e=lambda y:1.5*y*y-y; p=lambda y:-y+y*y/2
def y_of(a):
 t=q/a**3
 if t<1e-10: return 1+t
 return brentq(lambda y:(y-1)*np.sqrt(y)-t,1.0,max(2.,(2*t)**(2/3)+2))
a=np.unique(np.concatenate([np.logspace(-8,0,600),np.linspace(.01,1,300)]))
y=np.array([y_of(x) for x in a]); w=p(y)/e(y); rho=e(y)/e(1+d0)
np.savetxt('/home/hatch/workspace/beam-theory/beam_clock_rho_w_table.csv',
 np.c_[a,y,w,rho],delimiter=',',header='a,y,w,rho_clock_over_rho_clock0',comments='')
def run(H0=67.36,As=2.1e-9,clock=False):
 pars=camb.CAMBparams()
 pars.set_cosmology(H0=H0,ombh2=.02237,omch2=.1200,mnu=.06,omk=0,tau=.0544,TCMB=2.7255,nnu=3.044)
 pars.InitPower.set_params(As=As,ns=.9649)
 pars.set_for_lmax(300,lens_potential_accuracy=0); pars.WantTransfer=True; pars.set_matter_power(redshifts=[0,0.5,1],kmax=2)
 if clock:
  de=pars.DarkEnergy; de.cs2=1.0
  de.set_w_a_table(a,w)
 r=camb.get_results(pars); d=r.get_derived_params()
 cl=r.get_cmb_power_spectra(pars,CMB_unit='muK')['total']
 return dict(H0=H0,As=As,theta_star=float(d['thetastar']),r_drag=float(d['rdrag']),
  z_star=float(d['zstar']),z_drag=float(d['zdrag']),sigma8=float(r.get_sigma8()[-1]),
  age=float(d['age']),DA_star=float(d.get('DAstar',0)) if 'DAstar' in d else None,
  TT_low=[float(cl[l,0]) for l in [2,5,10,20,30]],Om_DE=float(r.omega_de))
out={}
out['lcdm']=run()
out['clock_fixed']=run(clock=True)
# refit H0 to match theta_star control (omb/c fixed)
f=lambda H: run(H0=H,clock=True)['theta_star']-out['lcdm']['theta_star']
# theta decreases/increases? bracket scan
vals=[(H,run(H0=H,clock=True)['theta_star']) for H in [66.5,67.36,68.2]]
out['H0_scan']=vals
lo,hi=66.5,68.2
if (vals[0][1]-out['lcdm']['theta_star'])*(vals[2][1]-out['lcdm']['theta_star'])<0:
 H=brentq(f,lo,hi,xtol=.005)
else: H=67.36
out['clock_H0refit']=run(H0=float(H),clock=True)
# As refit to sigma8 control at refit H0
As=2.1e-9*(out['lcdm']['sigma8']/out['clock_H0refit']['sigma8'])**2
out['clock_refit_As']=run(H0=float(H),As=float(As),clock=True)
out['table_checks']=dict(w_early=float(w[0]),w0=float(w[-1]),rho_z1100=float(np.interp(1/1101,a,rho)),
 n=len(a),camb=camb.__version__)
print(json.dumps(out,indent=1))
json.dump(out,open('/home/hatch/workspace/beam-theory/beam_clock_camb_arm1.json','w'),indent=1)
