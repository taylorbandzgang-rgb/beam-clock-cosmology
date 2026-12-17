import json, numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
Om,Or,Od,H0=.3138,9.20e-5,.6861,67.36
d0=1e-5; q=d0*np.sqrt(1+d0)
e=lambda y:1.5*y*y-y; p=lambda y:-y+y*y/2
M4=Od/e(1+d0)
def y_of(a):
 t=q/a**3
 if t<1e-8: return 1+t
 hi=max(2.,(2*t)**(2/3)+2)
 return brentq(lambda y:(y-1)*np.sqrt(y)-t,1.0,hi)
def clock(a): return M4*e(y_of(a))
def E2(a,lam=0,model=True):
 tot=Or/a**4+Om/a**3+(clock(a) if model else Od)
 return tot/(1+1.5*lam) if model else tot
# Note benchmark comparison: refit H0 so H(0) same => divide by E2(1)
out={}
for lam in [0.001,0.01]:
 norm=E2(1,lam)
 H=lambda a: np.sqrt(E2(a,lam)/norm)
 Hl=lambda a: np.sqrt(E2(a,0,False))
 chi=lambda z,HH: quad(lambda zz:1/((1+zz)**2*HH(1/(1+zz))),0,z)[0] if False else quad(lambda a:1/(a*a*HH(a)),1/(1+z),1,limit=200)[0]
 # growth subhorizon, mu=1+1.5lam (G_N/G_c), smooth DE
 def growth(mu,HH):
  def f(lna,s):
   a=np.exp(lna); h=HH(a); dh=(HH(a*1.001)-HH(a/1.001))/(2*np.log(1.001))/h
   Oma=Om/a**3/(E2(a,lam) if mu>1 else E2(a,0,False)) if False else Om/a**3/(h*h*norm*(1+1.5*lam) if mu>1 else h*h)
   return [s[1],-(2+dh)*s[1]+1.5*mu*Oma*s[0]]
  r=solve_ivp(f,[np.log(0.01),0],[0.01,0.01],dense_output=True,rtol=1e-8)
  return r
 g=growth(1+1.5*lam,H); gl=growth(1.0,Hl)
 # dispersion today F=(e+p)/c2 in M0^2H0^2: crit=3 M0^2H0^2 approx (s corr noted)
 c2=d0/(2+3*d0); F=3*(clock(1)+M4*p(1+d0))/c2; s=2+3*lam
 ks=np.logspace(-2,3,2000); om2=ks**2*(c2-lam/s+2*lam*ks**2/(s*F))
 out[str(lam)]=dict(F_M02H2=F,c2=c2,Gamma_max_H=float(np.sqrt(max(0,-om2.min()))),
  k_unstable_H=float(ks[om2<0].max()) if (om2<0).any() else 0,
  DA_zstar_ratio=float(chi(1089.9,H)/chi(1089.9,Hl)),
  H_z={str(z):float(H(1/(1+z))/Hl(1/(1+z))) for z in [0.5,1,2,1100]},
  growth_D0_ratio=float(g.y[0,-1]/gl.y[0,-1]),
  f0=float(g.y[1,-1]/g.y[0,-1]),f0_lcdm=float(gl.y[1,-1]/gl.y[0,-1]))
out['background']={str(z):dict(y=float(y_of(1/(1+z))),clock_frac=float(clock(1/(1+z))/(Or*(1+z)**4+Om*(1+z)**3+clock(1/(1+z)))),w=float(p(y_of(1/(1+z)))/e(y_of(1/(1+z))))) for z in [1e9,3400,1100,100,10,2,1,0]}
out['delta_scan']={}
for dd in [0.02,1e-3,1e-4,3e-5,1e-5]:
 # early radiation ratio asymptotic: e_c=1.5*M4*(q/a3)^(4/3), M4~2Od
 qq=dd; ratio=1.5*(Od/e(1+dd))*qq**(4/3)/Or
 out['delta_scan'][str(dd)]=dict(early_clock_over_radiation=float(ratio),w0=float(p(1+dd)/e(1+dd)))
# cutoff: omega^2=2M^4, M^4=2*rho_DE=2*0.686*3*Mpl^2 H0^2 => omega/H0 ~ sqrt(8.2)*Mpl/H0
Mpl_H0=2.435e27/1.44e-33 # eV/eV
out['cutoff']=dict(Mpl_over_H0=float(Mpl_H0),omega_over_H0=float(np.sqrt(8.23)*Mpl_H0),
 note="omega~sqrt(Mpl H0) class; cubic cutoff >> claimed 1e3 H0, estimate class only")
print(json.dumps(out,indent=1))
json.dump(out,open('/home/hatch/workspace/beam-theory/phase_clock_b_results.json','w'),indent=1)
