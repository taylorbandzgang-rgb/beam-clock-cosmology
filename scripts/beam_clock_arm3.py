import numpy as np, json
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
lam=2e-3; d0=1e-5; s=2+3*lam; Om=0.3138; Or=9.2e-5; Ox0=1-Om-Or
Q=d0*np.sqrt(1+d0)
def y(a):
    q=Q/a**3
    f=lambda yy:(yy-1)*np.sqrt(yy)-q
    return brentq(f,1,1+max(10,q**0.7+10))
def bg(a):
    yy=y(a); e=yy*(1.5*yy-1); e0=(1+d0)*(1.5*(1+d0)-1)
    rx=Ox0*e/e0; p=yy*(yy/2-1); w=p/e; c2=(yy-1)/(3*yy-1)
    E2=Or/a**4+Om/a**3+rx; H=np.sqrt(E2) # H0 units
    F=(rx*(1+w)/c2) if c2>0 else np.inf # in rho_crit0=3M0^2H0^2 units? e here fraction*3M2H02
    # F/(M0^2 H0^2)=3*rx*(1+w)/c2
    return yy,rx,w,c2,H,3*rx*(1+w)/c2
def ceff(a,k): # k comoving /H0, kp=k/a
    yy,rx,w,c2,H,F=bg(a); kp=k/a
    return c2-lam/s+2*lam*kp**2/(s*F)
# instability onset/cumulative for k modes
res={}
for k in [0.1,0.3,1,3,10,30]:
    aa=np.logspace(-3,0,2000); gam=[]
    for a in aa:
        o2=ceff(a,k)*(k/a)**2; gam.append(np.sqrt(-o2) if o2<0 else 0)
    gam=np.array(gam); H=np.array([bg(a)[4] for a in aa])
    ef=np.trapz(gam/H,np.log(aa))  # int Gamma dt, dt=dlna/H (H0 units)
    neg=aa[gam>0]
    res[str(k)]=dict(cumulative_efolds=float(ef),growth_factor=float(np.exp(ef)),
      Gamma_max_over_H=float(np.max(gam/H)), onset_a=float(neg.min()) if len(neg) else None,
      ceff_today=float(ceff(1,k)))
print(res)
# Fluid Boltzmann-lite, conformal eqs, quasi-static Poisson, x=ln a
def run(k,model):
    mu=1+3*lam/2 if model=='clock' else 1.0
    def rhs(x,Y):
        a=np.exp(x); dc,tc,dx,tx=Y
        yy,rx,w,c2,H,F=bg(a); Hc=a*H
        if model=='lcdm': rx=Ox0; w=-1; H=np.sqrt(Or/a**4+Om/a**3+Ox0); Hc=a*H; cs=0
        else: cs=ceff(a,k)
        # -k2 Phi =1.5 a2 (Om a-3 dc+rx dx)  [H0 units, 4piG rho_crit=1.5H0^2]
        src=Om/a**3*dc+(rx*dx if model=='clock' else 0)
        Phi=-1.5*a**2*mu*src/k**2
        ddc=-tc
        dtc=-Hc*tc+k**2*Phi
        if model=='clock':
            # dw/dlna numeric
            dw=(bg(a*1.001)[2]-bg(a*0.999)[2])/(2*0.001)
            ddx=-(1+w)*tx-3*Hc*(c2-w)*dx  # khronometric k4 is metric gradient, not fluid friction
            dtx=-(1-3*c2)*Hc*tx-(dw*Hc/(1+w))*tx+cs*k**2*dx/(1+w)+k**2*Phi
        else: ddx=dtx=0
        return np.array([ddc,dtc,ddx,dtx])/Hc
    a0=1/51; yy,rx,w,c2,H,F=bg(a0); Hc=a0*H
    Y0=[1,-Hc,(1+w) if model=='clock' else 0,-Hc if model=='clock' else 0]
    sol=solve_ivp(rhs,[np.log(a0),0],Y0,dense_output=True,rtol=1e-8,atol=1e-11,max_step=0.02)
    out={}
    for z in [2,1,0.5,0]:
        a=1/(1+z); dc,tc,dx,tx=sol.sol(np.log(a)); yy,rx,w,c2,H,F=bg(a)
        if model=='lcdm': rx=0
        Phi=-1.5*a**2*mu*(Om/a**3*dc+rx*dx)/k**2
        out[z]=dict(a=a,dc=float(dc),dx=float(dx),Phi=float(Phi),clock_src_frac=float(rx*dx/(Om/a**3*dc)) if model=='clock' else 0)
    return out
modes={}
for k in [0.3,1,3,10,30]:
    c=run(k,'clock'); l=run(k,'lcdm')
    # ISW amplitude proxy: Phi(z2)-Phi(0) (decay), normalized same IC dc(z50)
    ic=c[2]['Phi']-c[0]['Phi']; il=l[2]['Phi']-l[0]['Phi']
    modes[str(k)]=dict(clock=c,lcdm=l,ISW_ampl_ratio=float(ic/il),Phi0_ratio=float(c[0]['Phi']/l[0]['Phi']))
    print(k,modes[str(k)]['ISW_ampl_ratio'],modes[str(k)]['Phi0_ratio'],c[0])
json.dump(dict(instability=res,modes=modes,lam=lam,delta0=d0),open('/home/hatch/workspace/beam-theory/beam_clock_arm3_results.json','w'),indent=1)
