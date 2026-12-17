import json, numpy as np
from scipy.integrate import solve_ivp
h=.67777; Om=(.02237+.1200+.00064)/h**2; Or=9.2e-5; Ode=1-Om-Or
t=np.genfromtxt('/home/hatch/workspace/beam-theory/beam_clock_rho_w_table.csv',delimiter=',',names=True)
lr=np.log(t['rho_clock_over_rho_clock0']); la=np.log(t['a'])
def E2(a): return Om*a**-3+Or*a**-4+Ode*np.exp(np.interp(np.log(a),la,lr))
def growth(mu, ai=1/1100):
 def rhs(x,Y):
  a=np.exp(x); e2=E2(a); dlnH=(np.log(E2(a*1.0001))-np.log(E2(a/1.0001)))/(2*np.log(1.0001))/2
  D,V=Y; return [V, -(2+dlnH)*V+1.5*mu*Om*a**-3/e2*D]
 s=solve_ivp(rhs,[np.log(ai),0],[ai,ai],dense_output=True,rtol=1e-10,atol=1e-12)
 return s
out={'Om_refit':Om,'Ode':Ode,'H0':67.777}
ctrl=growth(1.0)
for lam in [1e-3,1e-2]:
 mu=1+1.5*lam; s=growth(mu); r={}
 for z in [0,.5,1,2]:
  a=1/(1+z); D,V=s.sol(np.log(a)); D0,V0=ctrl.sol(np.log(a))
  f=V/D; f0=V0/D0
  r[f'z{z}']={'D_ratio':float(D/D0),'f':float(f),'f_LCDM':float(f0),'fsigma8_ratio_fixed_rec':float((V)/(V0))}
 # sigma8: arm1 mu=1 refit sigma8 .81102, fixed delta at rec approx
 D=float(s.sol(0)[0]/ctrl.sol(0)[0]); sig=.81102*D
 r.update(mu=mu,Sigma_MG=mu,Sigma_over_mu=1.0,sigma8=sig,S8=float(sig*np.sqrt(Om/.3)),
   S8_LCDM_same=float(.81102*np.sqrt(Om/.3)),
   lensing_amp_ratio_z2=float(mu*r['z2']['D_ratio']),
   lensing_power_ratio_z2=float((mu*r['z2']['D_ratio'])**2),
   corrections_k100H={'F_over_M2k2':16.5/10000,'H2_k2':1e-4})
 out[f'lambda_{lam}']=r
json.dump(out,open('/home/hatch/workspace/beam-theory/beam_clock_arm2.json','w'),indent=1)
print(json.dumps(out,indent=1))
