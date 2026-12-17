"""Numeric harness for stage3 exact equations. State (psi,pi,delta,theta),
A=psi, sigma/psidot/pidot from sympy constraints in class_stage3_equations.json.
Units H0=1,M0^2=1. Bg CDM+clock only (no radiation/baryons), P=-X+X^2/(2M4),
delta0=1e-5, H(1)=1, Omega_c=0.3138 of 3(1+3lam/2)H^2. IC a=0.02 proxy:
delta=1, theta=-H, (psi,pi) solved from sigma=0 and pidot=w*psi
(no clock density pert; QS/no-iso proxy, NOT primordial adiabatic series). No Cl."""
import json,numpy as np,sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J=json.load(open('/home/hatch/workspace/beam-theory/class_stage3_equations.json'))
names='a H Hdot w wdot P0 PX PXX PXXX rhoc k lam M2 psi pi delta theta'.split()
S=sp.symbols(' '.join(names)); D=dict(zip(names,S))
funcs={n:sp.lambdify(S,sp.sympify(J[n].replace('lambda','lam'),locals=D),'numpy') for n in ['sigma','psidot','pidot']}
d0=1e-5; Om=0.3138; Q=d0*np.sqrt(1+d0)
_lna=np.linspace(np.log(5e-4),0,3000)
def _y(a):
 q=Q/a**3; return brentq(lambda y:(y-1)*np.sqrt(y)-q,1,1+max(10,q**.7+10))
_ys=np.array([_y(np.exp(x)) for x in _lna])
class Model:
 def __init__(s,lam):
  s.lam=lam; s.sf=1+1.5*lam; y0=1+d0; s.M4=3*s.sf*(1-Om)/(1.5*y0**2-y0); s.rhoc0=3*s.sf*Om
 def bg(s,a):
  y=float(np.interp(np.log(a),_lna,_ys)); M4=s.M4
  rhoc=s.rhoc0/a**3; rhox=M4*(1.5*y**2-y); H=np.sqrt((rhoc+rhox)/(3*s.sf))
  w=np.sqrt(2*y*M4); PX=y-1; PXX=1/M4; P0=M4*(y**2/2-y); K=PX+PXX*w**2
  return dict(a=a,H=H,Hdot=-(rhoc+w**2*PX)/(2*s.sf),w=w,wdot=-3*H*PX*w/K,P0=P0,PX=PX,PXX=PXX,PXXX=0.0,rhoc=rhoc,y=y,c2=PX/K,F=w**2*K)
 def derivs(s,a,k,Y,rhoc_pert=True):
  psi,pi,delta,theta=Y; b=s.bg(a); v=dict(b); v.update(k=k,lambda_=s.lam)
  args=[a,b['H'],b['Hdot'],b['w'],b['wdot'],b['P0'],b['PX'],b['PXX'],0.0,b['rhoc'] if rhoc_pert else 0.0,k,s.lam,1.0,psi,pi,delta,theta]
  sig=float(funcs['sigma'](*args)); psd=float(funcs['psidot'](*args)); pid=float(funcs['pidot'](*args))
  return np.array([psd,pid,-theta+3*psd,-2*b['H']*theta+k**2*psi/a**2]),sig,b
def run(lam,k):
 m=Model(lam); a0=0.02; b=m.bg(a0)
 delta=1.0; theta=-b['H']
 def F(Y): d,sig,_=m.derivs(a0,k,[Y[0],Y[1],delta,theta]); return np.array([sig,d[1]-b['w']*Y[0]])
 F0=F([0,0]); Jac=np.column_stack([F([1,0])-F0,F([0,1])-F0]); psi,pi=np.linalg.solve(Jac,-F0)
 Y0=np.array([psi,pi,delta,theta])
 f=lambda x,Y: m.derivs(np.exp(x),k,Y)[0]/m.bg(np.exp(x))['H']
 sol=solve_ivp(f,[np.log(a0),0],Y0,method='Radau',rtol=1e-9,atol=1e-12,dense_output=True)
 return m,sol,Y0
res={'modes':{},'dispersion_today':{},'lambda0_kessence':{}}
for k in [0.3,1,3,10,30,100]:
 o={}
 for lam in [0.002,0.0]:
  m,sol,Y0=run(lam,k); Y=sol.y[:,-1]
  o[str(lam)]=dict(success=bool(sol.success),nfev=int(sol.nfev),psi=float(Y[0]),pi=float(Y[1]),delta=float(Y[2]),theta=float(Y[3]),IC=Y0.tolist())
 o['delta_ratio']=o['0.002']['delta']/o['0.0']['delta']; o['psi_ratio']=o['0.002']['psi']/o['0.0']['psi']
 res['modes'][str(k)]=o; print(k,o['delta_ratio'],o['psi_ratio'],o['0.002']['delta'],o['0.002']['psi'],o['0.002']['success'],o['0.002']['nfev'])
# frozen-coefficient clock subsystem (delta=theta=0, rhoc_pert=0, bg retained) eigenvalues today
for lam in [0.002,0.0]:
 m=Model(lam); b=m.bg(1.0)
 for k in [0.3,1,2,3,10,30,100,1000,10000]:
  Jac=np.zeros((2,2))
  for j in range(2):
   e=np.zeros(4); e[j]=1; Jac[:,j]=m.derivs(1.0,k,e,rhoc_pert=False)[0][:2]
  ev=np.linalg.eigvals(Jac); det=float(np.linalg.det(Jac))
  adm=(b['c2']-lam/(2+3*lam))*k**2+2*lam*k**4/((2+3*lam)*b['F']) if lam else b['c2']*k**2
  d=dict(det_omega2eff=det,eig=[[float(x.real),float(x.imag)] for x in ev],ADM_omega2=float(adm),c2=b['c2'],F=b['F'])
  (res['dispersion_today'] if lam else res['lambda0_kessence'])[str(k)]=d
  print('disp',lam,k,'det',det,'ADM',adm,'ev',ev)
json.dump(res,open('/home/hatch/workspace/beam-theory/class_stage3_numeric.json','w'),indent=1)
# (residual check appended: pi eq not used in ODE, finite-diff piddot)
names2=names+['A','Adot','psidot','pidot','piddot','sigma']; S2=sp.symbols(' '.join(names2)); D2=dict(zip(names2,S2))
eqpi=sp.lambdify(S2,sp.sympify(J['equations']['pi'].replace('lambda','lam'),locals=D2),'numpy')
res['pi_eq_residual']={}
for k in [10,30]:
 m,sol,Y0=run(0.002,k)
 for a in [0.1,0.3,1.0]:
  x=np.log(a); h=1e-5
  pid=lambda xx: m.derivs(np.exp(xx),k,sol.sol(xx))[0][1]
  piddot=(pid(x+h)-pid(x-h))/(2*h)*m.bg(a)['H']; Y=sol.sol(x); d,sig,b=m.derivs(a,k,Y)
  args=[a,b['H'],b['Hdot'],b['w'],b['wdot'],b['P0'],b['PX'],b['PXX'],0,b['rhoc'],k,0.002,1,Y[0],Y[1],Y[2],Y[3],Y[0],d[0],d[0],d[1],piddot,sig]
  res['pi_eq_residual'][f'k{k}_a{a}']=float(eqpi(*args))
json.dump(res,open('/home/hatch/workspace/beam-theory/class_stage3_numeric.json','w'),indent=1)
print(res['pi_eq_residual'])
