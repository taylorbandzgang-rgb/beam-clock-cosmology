import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, brentq
c=299792.458; wb0=0.02236
# data
mean=np.array([1.7502,301.471,0.02236]); sig=np.array([0.0046,0.090,0.00015])
corr=np.array([[1,.46,-.66],[.46,1,-.33],[-.66,-.33,1.]]); Cov=corr*np.outer(sig,sig); iC=np.linalg.inv(Cov)
bao=[(.106,2.9762,.1329),(.15,4.4657,.1681),(.38,10.23,None)] # use DV below instead
# BOSS DV*(rdfid/rd):1477+-16 etc, rdfid=147.78? Use DM/DH points from search table (uncorrelated approx)
bao_dm=[(.38,10.23,.17),(.51,13.36,.21),(.61,15.45,.26)]
bao_dh=[(.38,25.00,.76),(.51,22.33,.58),(.61,20.00,.56)]
bao_dv=[(.106,2.9762,.1329),(.15,4.4657,.1681)]
growth=[(.38,.4975,.0451),(.51,.4575,.0377),(.61,.4361,.0344)]
def y_of_a(a,d=1e-5):
 Q=d*np.sqrt(1+d); t=Q/a**3
 # (y-1)sqrt y=t solve
 return brentq(lambda y:(y-1)*np.sqrt(y)-t,1,1+max(10,(t+1)**(2/3)*3))
def clock_ratio(a):
 y=y_of_a(a); y0=1+1e-5
 return (1.5*y*y-y)/(1.5*y0*y0-y0)
# cache interp
aa=np.logspace(-5,0,400); cr=np.array([clock_ratio(a) for a in aa])
def model(p,lam=2e-3,clock=True):
 H0,wc,s8=p; h=H0/100; wb=wb0; wm=wb+wc; Om=wm/h**2
 Or=9.2e-5*(0.6736/h)**2 if False else 4.18e-5/h**2  # photons+nu approx omega_r
 Ode=1-Om-Or
 def E(z):
  a=1/(1+z); de=np.interp(np.log(a),np.log(aa),cr) if clock else 1.0
  return np.sqrt(Or*(1+z)**4+Om*(1+z)**3+Ode*de)
 def DM(z): return c/H0*quad(lambda zz:1/E(zz),0,z,limit=200)[0]
 def rs(z):
  # integral a
  Rb=31500*wb*(2.7255/2.7)**-4  # 3wb/(4 wgamma) approx? 31500*wb? check: 3/(4wg)=31500? wg=2.47e-5 =>30364, times wb
  f=lambda a: 1/(a*a*E(1/a-1)*np.sqrt(3*(1+Rb*a)))
  return c/H0*quad(f,0,1/(1+z),limit=300)[0]
 zstar=1089.9; zd=1059.9; dm=DM(zstar); rstar=rs(zstar); rd=rs(zd)
 R=np.sqrt(Om)*H0*dm/c; lA=np.pi*dm/rstar
 chi_cmb=float((np.array([R,lA,wb])-mean)@iC@(np.array([R,lA,wb])-mean))
 chi_bao=0
 for z,v,e in bao_dm: chi_bao+=((DM(z)/rd-v)/e)**2
 for z,v,e in bao_dh: chi_bao+=(((c/(H0*E(z)))/rd-v)/e)**2
 for z,v,e in bao_dv:
  DV=(DM(z)**2*c*z/(H0*E(z)))**(1/3); chi_bao+=((DV/rd-v)/e)**2
 # growth ODE in ln a, mu
 mu=1+1.5*lam if clock else 1
 def rhs(x,Y):
  a=np.exp(x); z=1/a-1; Ez=E(z)
  # dlnH/dlna numeric
  d=1e-4; dlnH=(np.log(E(1/np.exp(x+d)-1))-np.log(E(1/np.exp(x-d)-1)))/(2*d)
  Oma=Om*a**-3/Ez**2
  return [Y[1],-(2+dlnH)*Y[1]+1.5*Oma*mu*Y[0]]
 sol=solve_ivp(rhs,[np.log(0.01),0],[0.01,0.01],dense_output=True,rtol=1e-7,atol=1e-9)
 D0=sol.sol(0)[0]; chi_g=0; fs={}
 for z,v,e in growth:
  x=np.log(1/(1+z)); D,Dp=sol.sol(x); f=Dp/D; pred=f*s8*D/D0; fs[str(z)]=pred; chi_g+=((pred-v)/e)**2
 # Planck sigma8 prior proxy for As normalization: LCDM sigma8 .811+-.006; clock s8 is actual, prior applies to primordial norm s8/(growth enhancement approx D0 ratio?) -- simplified: no prior, report
 return dict(chi_cmb=chi_cmb,chi_bao=float(chi_bao),chi_growth=float(chi_g),R=float(R),lA=float(lA),rd=float(rd),Om=float(Om),fs8=fs,D0=float(D0))
def fit(lam,clock=True):
 f=lambda p: (lambda m:m['chi_cmb']+m['chi_bao']+m['chi_growth']+((p[2]-0.811)/0.02)**2)(model(p,lam,clock)) # weak s8 prior .02 stated
 r=minimize(f,[67.5,0.120,0.811],method='Nelder-Mead',options=dict(maxiter=120,xatol=1e-4,fatol=1e-4))
 m=model(r.x,lam,clock); return dict(params=r.x.tolist(),chi2=float(r.fun),**m)
out={}
out['lcdm']=fit(0,False); print('lcdm',out['lcdm'])
for lam in [0,1e-3,2e-3,3e-3,4e-3]:
 out[f'lam_{lam}']=fit(lam,True); print(lam,out[f'lam_{lam}'])
json.dump(out,open('/home/hatch/workspace/beam-theory/beam_clock_likelihood_results.json','w'),indent=2)
