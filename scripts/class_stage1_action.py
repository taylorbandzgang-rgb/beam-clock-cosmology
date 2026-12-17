import sympy as sp, json
eps,a,H,w,k,lam,M2=sp.symbols('eps a H w k lambda M2', positive=True)
A,psi,pi,pid,sig,sdot=sp.symbols('A psi pi pid sigma sdot')
P0,PX,PXX=sp.symbols('P0 PX PXX')
# Fourier amplitudes; spatial derivs: d_x pi -> i k pi etc; use real quadratic form with k^2 pi*sig sign: u^x d_x sigma = -(?) compute: u_x=-(ik pi)/w, u^x=-(ik pi)/(a^2 w), d_x sigma=ik sig => +k^2 pi sig/(a^2 w)
# X: w^2/2*(1-2eA?) exact: -1/2[gtt^-1 (w+e pid)^2 + a^-2(1+2e psi)(e k pi)^2 ] gtt^-1=-(1-2eA+4e^2A^2)
X=sp.Rational(1,2)*(1-2*eps*A+4*eps**2*A**2)*(w+eps*pid)**2-sp.Rational(1,2)*eps**2*k**2*pi**2/a**2
X0=w**2/2
P=P0+PX*(X-X0)+PXX*(X-X0)**2/2
sqrtmg=a**3*(1+eps*A-eps**2*A**2/2)*(1-3*eps*psi+sp.Rational(3,2)*eps**2*psi**2) # sqrt(1+2A)~1+A-A2/2 ; (1-2psi)^1.5=1-3psi+3/2 psi2? check: 1.5*-2=-3, .375*4=1.5 yes
# u^t = (w+e pid)/sqrt(2X_spatial?) N=sqrt(-(dPhi)^2)=sqrt(2X); u^t= -gtt^-1 (w+e pid)/N=(1-2eA+4e2A2)(w+e pid)/sqrt(2X)
N=sp.sqrt(2*X)
ut=(1-2*eps*A+4*eps**2*A**2)*(w+eps*pid)/N
sigma=3*H+eps*sig
sigmadot=sp.symbols('Hdot')*3+eps*sdot
Hdot=sp.symbols('Hdot')
udsigma=ut*sigmadot+eps**2*k**2*pi*sig/(a**2*w)  # leading spatial
L=sqrtmg*(M2*lam*(udsigma+sigma**2/2)+P)
L2=sp.expand(sp.series(L,eps,0,3).removeO().coeff(eps,2))
L1=sp.expand(sp.series(L,eps,0,3).removeO().coeff(eps,1))
print('L1/a3='); sp.pprint(sp.simplify(L1/a**3))
print('L2/a3='); sp.pprint(sp.collect(sp.expand(L2/a**3),[sig,sdot,pid,A,psi,pi]))
json.dump({'L1':str(sp.simplify(L1/a**3)),'L2':str(sp.expand(L2/a**3))},open('/home/hatch/workspace/beam-theory/class_stage1_action.json','w'),indent=1)
# validation limits numeric dispersion from kinetic test
def omega2(kk,lam_,c2,F,M=1.0):
    s=2+3*lam_; return (c2-lam_/s)*kk**2+2*lam_*M*kk**4/(s*F)
print('lambda0',omega2(10,0,0.3,1),0.3*100)
print('QS mu lambda .002',1+3*.002/2)
print('ADM k=1,10,100', [omega2(kk,.002,1e-4,3) for kk in (1,10,100)])
