"""Stage 3: exact Newtonian-gauge linear equations, Beam Clock lambda+sigma.
Full scalar metric (A,psi,B,E), real cos(kx) mode, EH+P(X)+auxiliary sigma
varied with sympy, B=E=0 AFTER variation (gives momentum + anisotropic eqs).
CDM: external dust source in metric EL eqs, dS_m/dq=(1/2)sqrt(-g)T^mn dg_mn/dq
linearised (dT=delta-2A, T0x=rhoc*theta/k sin, theta=div dx/dt); dust
continuity/Euler imposed separately. L2_hat=2< L2 > over x.
NOTE: stage1 sigma-pi gradient sign was +; exact real-mode derivation gives
-M2*lambda*k^2*pi*sigma/(a^2 w) (sigma eom then = div u). Corrected here.
"""
import sympy as sp, pickle
t,x,eps,k,lam,M2=sp.symbols('t x eps k lambda M2')
a=sp.Function('a',positive=True)(t); w=sp.Function('w',positive=True)(t)
A,psi,B,E,pi,sig=[sp.Function(n)(t) for n in ['A','psi','B','E','pi','sigma']]
P0,PX,PXX=[sp.Function(n)(t) for n in ['P0','PX','PXX']]
c,sn=sp.cos(k*x),sp.sin(k*x)
coords=[t,x,sp.Symbol('yy'),sp.Symbol('zz')]
g=sp.zeros(4,4)
g[0,0]=-(1+2*eps*A*c)
g[0,1]=g[1,0]=eps*a*(-k*B*sn)  # a d_x(B cos)
g[1,1]=a**2*(1-2*eps*psi*c-2*eps*k**2*E*c) # +2 d_x^2(E cos)=-2k2E c
g[2,2]=a**2*(1-2*eps*psi*c); g[3,3]=g[2,2]
# inverse series to eps^2
g0=g.subs(eps,0); g1=sp.diff(g,eps).subs(eps,0)
gi0=g0.inv()
gi=gi0-eps*gi0*g1*gi0+eps**2*gi0*g1*gi0*g1*gi0
def ser(e,n=3):
    e=sp.expand(e)
    return sum(e.coeff(eps,i)*eps**i for i in range(n))
gi=gi.applyfunc(lambda e:ser(e))
dg=[[[sp.diff(g[m,n],coords[l]) for n in range(4)] for m in range(4)] for l in range(4)] # dg[l][m][n]
Gam=[[[ser(sum(gi[m,l]*(dg[n][l][r]+dg[r][l][n]-dg[l][n][r]) for l in range(4))/2) for r in range(4)] for n in range(4)] for m in range(4)]
print('gamma done',flush=True)
R=0
for m in range(4):
 for n in range(4):
  # R_mn = d_l Gam^l_mn - d_n Gam^l_ml + Gam Gam - ...
  Rmn=sum(sp.diff(Gam[l][m][n],coords[l])-sp.diff(Gam[l][m][l],coords[n]) for l in range(4))
  Rmn+=sum(Gam[l][l][r]*Gam[r][m][n]-Gam[l][n][r]*Gam[r][m][l] for l in range(4) for r in range(4))
  R+=gi[m,n]*ser(Rmn)
R=ser(R); print('R done',flush=True)
detg=ser(g.det()); sqrtmg=ser(sp.sqrt(-detg).series(eps,0,3).removeO())
# clock
Phi_t=w+eps*sp.diff(pi,t)*c; Phi_x=eps*(-k*pi*sn)
dPhi=[Phi_t,Phi_x,0,0]
X=ser(-sum(gi[m,n]*dPhi[m]*dPhi[n] for m in range(4) for n in range(4))/2)
X0=w**2/2
P=ser(P0+PX*(X-X0)+PXX*(X-X0)**2/2)
# u^mu = -g^mu nu d_nu Phi / sqrt(2X)
Ninv=ser((1/sp.sqrt(2*X)).series(eps,0,3).removeO())
u=[ser(-sum(gi[m,n]*dPhi[n] for n in range(4))*Ninv) for m in range(4)]
H=sp.diff(a,t)/a
sigma_full=3*H+eps*sig*c
dsig=[sp.diff(sigma_full,t),sp.diff(sigma_full,x),0,0]
udsig=ser(sum(u[m]*dsig[m] for m in range(4)))
L=ser(sqrtmg*(M2*R/2 + M2*lam*(udsig+sigma_full**2/2) + P))
print('L done',flush=True)
def avg(e):
    e=sp.expand(e)
    e=e.replace(lambda q: q.is_Pow and q.base==sn and q.exp>=2, lambda q: (1-c**2)**(int(q.exp)//2)*sn**(int(q.exp)%2))
    e=sp.expand(e); out=0
    import math
    for term in sp.Add.make_args(e):
        if term.has(sn): continue
        p=sp.degree(term,c) if term.has(c) else 0
        if p%2: continue
        m=int(p)//2
        out+=sp.expand(term/c**p)*sp.Rational(math.factorial(2*m),4**m*math.factorial(m)**2)
    return sp.expand(out)
L0=avg(L.coeff(eps,0)); L1=avg(L.coeff(eps,1)); L2=2*avg(L.coeff(eps,2))
print('L0',sp.simplify(L0)); print('L1',sp.simplify(L1))
print('L2 terms',len(sp.Add.make_args(L2)))
pass


# EL equations
rhoc,dT,theta=sp.symbols('rhoc dT theta')
qs=[A,psi,B,E,pi,sig]
def EL(L,q):
    return sp.expand(sp.diff(L,q)-sp.diff(sp.diff(L,sp.diff(q,t)),t)+sp.diff(sp.diff(L,sp.diff(q,t,2)),t,2))
# source terms 2*avg[1/2 sqrt T^mn dg_mn/dq], linear
sqrtlin=a**3*(1+eps*(A-3*psi-k**2*E)*c)
T=sp.zeros(4,4); T[0,0]=rhoc*(1+eps*dT*c); T[0,1]=T[1,0]=eps*rhoc*theta/k*sn
dgdq={A:sp.zeros(4,4),psi:sp.zeros(4,4),B:sp.zeros(4,4),E:sp.zeros(4,4)}
dgdq[A][0,0]=-2*c
for i in range(1,4): dgdq[psi][i,i]=-2*a**2*c
dgdq[B][0,1]=dgdq[B][1,0]=-a*k*sn
dgdq[E][1,1]=-2*a**2*k**2*c
eqs={}
for q in qs:
    e=EL(L2,q)
    if q in dgdq:
        src=sp.expand(sqrtlin*sum(T[m,n]*dgdq[q][m,n] for m in range(4) for n in range(4))/2)
        e=sp.expand(e+2*avg(src.coeff(eps,1)))
    # gauge fix B=E=0 after variation
    subs={B:0,E:0,sp.diff(B,t):0,sp.diff(E,t):0,sp.diff(B,t,2):0,sp.diff(E,t,2):0}
    e=sp.expand(e.subs(subs))
    eqs[str(q.func)]=sp.expand(e/a**3)
    print('\n===',q,'===\n',sp.factor(eqs[str(q.func)]))


aniso=sp.expand(3*eqs['E']/k**2-eqs['psi'])
print('\nANISO',sp.factor(aniso))
print('\nTRACE+? psi eq',sp.factor(eqs['psi']))

# plain symbols
H_,Hd,wd=sp.symbols('H Hdot wdot')
aa,ww=sp.symbols('a w',positive=True)
A_,p_,pi_,s_,d_,th_=sp.symbols('A psi pi sigma delta theta')
A1,p1,p2,pi1,pi2,s1=sp.symbols('Adot psidot psiddot pidot piddot sigmadot')
P0_,PX_,PXX_,PXXX=sp.symbols('P0 PX PXX PXXX')
rep={sp.diff(a,t,2):aa*(Hd+H_**2),sp.diff(a,t):aa*H_,a:aa,
 sp.diff(w,t):wd,w:ww,sp.diff(PX,t):PXX_*ww*wd,sp.diff(PXX,t):PXXX*ww*wd,sp.diff(P0,t):PX_*ww*wd,
 P0:P0_,PX:PX_,PXX:PXX_,sp.diff(A,t):A1,sp.diff(psi,t,2):p2,sp.diff(psi,t):p1,
 sp.diff(pi,t,2):pi2,sp.diff(pi,t):pi1,sp.diff(sig,t):s1,A:A_,psi:p_,pi:pi_,sig:s_,dT:d_-2*A_}
def plain(e): return sp.expand(e.subs(rep))
E={kk:plain(v) for kk,v in eqs.items()}; E['aniso']=plain(aniso)
for kk,v in E.items(): print(kk,'=',sp.factor(v))
# A=psi
EA=sp.expand(E['A'].subs(A_,p_)); EB=sp.expand(E['B'].subs(A_,p_))
ES=sp.expand(k**2*pi_/(aa**2*ww)-3*H_*p_-3*p1-s_) # sigma definition
sig_sol=sp.solve([EB,ES],[s_,p1],dict=True)[0]
print('sigma=',sp.simplify(sig_sol[s_])); print('psidot=',sp.simplify(sig_sol[p1]))
psi_sol=sp.solve(EA.subs(s_,sig_sol[s_]),p_)[0]
print('psi=',sp.simplify(psi_sol))

psi2=sp.solve(EA.subs({s_:sig_sol[s_],p1:sig_sol[p1]}),p_)[0]
print('PSI2=',sp.simplify(psi2))
# bg subs rhoc
rhoc_bg=3*M2*(1+sp.Rational(3,2)*lam)*H_**2-(ww**2*PX_-P0_)
print('PSI2 bg=',sp.simplify(psi2.subs(rhoc,rhoc_bg)))
print('EA bg=',sp.factor(sp.expand(EA.subs(rhoc,rhoc_bg))))


# QS static external source (derivs=0; B eq then fixes theta, not used)
qs=sp.solve([sp.expand(ES.subs({p1:0})), sp.expand(E['pi'].subs({A_:p_,A1:0,p1:0,pi1:0,pi2:0})), sp.expand(EA.subs({p1:0,pi1:0}))],[s_,pi_,p_],dict=True)[0]
qs_ratio=sp.series(sp.simplify(qs[p_]/(-aa**2*rhoc*d_/(2*M2*k**2))),k,sp.oo,3)
print('QS psi/Poisson(M0) =',qs_ratio)
# Non-singular state reduction: state (psi,pi,delta,theta), A=psi,
# sigma & psidot from B+sigma-def, pidot from 00 constraint (EA)
pidot_sol=sp.solve(EA.subs({s_:sig_sol[s_],p1:sig_sol[p1]}),pi1)[0]
print('pidot=',sp.simplify(pidot_sol))
import json
out=dict(equations={kk:str(v) for kk,v in E.items()},
 L2=str(L2), sigma=str(sp.simplify(sig_sol[s_])), psidot=str(sp.simplify(sig_sol[p1])),
 pidot=str(sp.simplify(pidot_sol)), aniso=str(E['aniso']), QS_ratio=str(qs_ratio),
 psi_algebraic_bg=str(sp.simplify(psi2.subs(rhoc,rhoc_bg))),
 note="A=psi exact; sigma def k^2 pi/(a^2 w)-3H psi-3psidot; equations=0, EL of L2_hat/a^3 (B eq as printed); dT=delta-2A substituted")
json.dump(out,open('/home/hatch/workspace/beam-theory/class_stage3_equations.json','w'),indent=1)
print('written')
