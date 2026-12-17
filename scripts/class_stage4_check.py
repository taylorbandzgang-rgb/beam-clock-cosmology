import sympy as sp
# symbols
a,k,H,Hd,u,P0,PX,PXX,PXXX,lam,M2,phi,psi,phip,pi,q,delta,theta=sp.symbols('a k H Hd u P0 PX PXX PXXX lam M2 phi psi phip pi q delta theta')
F1=PX+PXX*u**2
rho=PX*u**2-P0
w=P0/rho; cs2=PX/F1
udot=-3*H*PX*u/F1
# A=psi (CLASS), psidot3=phip/a, pidot=q+u*psi, pi from theta
A=psi; psidot=phip/a; psi3=phi
pi_e=a*u*theta/k**2
pidot=q+u*A
sigma=k**2*pi_e/(a**2*u)-3*H*A-3*psidot
# stage3 pi eq: solve piddot ; Adot symbol cancels with qdot def
Adot,qdot=sp.symbols('Adot qdot')
piddot=qdot+udot*A+u*Adot
eq=(3*A*H*PX*u + 3*A*H*PXX*u**3 + A*PX*udot + 4*A*PXX*u**2*udot + A*PXXX*u**4*udot + Adot*PX*u + Adot*PXX*u**3 - 3*H*PX*pidot + 9*H*PX*psi3*u - 3*H*PXX*pidot*u**2 + 3*Hd*M2*k**2*lam*pi_e/(a**2*u**2) - M2*k**2*lam*sigma/(a**2*u) - PX*piddot + 3*PX*psi3*udot + 3*PX*psidot*u - PX*k**2*pi_e/a**2 - PXX*piddot*u**2 - 3*PXX*pidot*u*udot + 3*PXX*psi3*u**2*udot - PXXX*pidot*u**3*udot)
print("Adot coeff", sp.simplify(sp.expand(eq).coeff(Adot)))
sol=sp.solve(eq,qdot)[0]
# delta = F1*u*q/rho ; cosmic deltadot
F1dot=3*u*udot*PXX+u**3*PXXX*udot
rhodot=-3*H*(rho+P0)
deltadot=sp.diff(F1*u/rho,u)*0  # do manually below (F1,rho as indep rates)
deltadot=(F1dot*u*q+F1*udot*q+F1*u*sol)/rho - F1*u*q*rhodot/rho**2
# substitute q = delta*rho/(F1 u)
deltadot=sp.simplify(deltadot.subs(q,delta*rho/(F1*u)))
# CLASS conformal standard: delta' = -(1+w)(theta-3phip)-3(cs2-w)Hc delta -9(1+w)(cs2-ca2)... ca2=cs2
Hc=a*H
std_conf=-(1+w)*(theta-3*phip)-3*(cs2-w)*Hc*delta
extra_conf=sp.simplify(a*deltadot-std_conf)
print("extra_conf =", sp.factor(extra_conf))
# claimed: lam*M2/rho*(3*Hd*theta - k^2*Sigma/a^2), Sigma=a*sigma
Sigma=theta-3*Hc*psi-3*phip
claim=lam*M2/rho*(3*Hd*theta-k**2*Sigma/a**2)
print("extra-claim simplify:", sp.simplify(extra_conf-claim))
# theta' kinematical: theta=k2 pi/(a u); theta'_conf = a*d/dt
thetap=sp.simplify(a*(k**2*pidot.subs(q,delta*rho/(F1*u))/(a*u)-theta*(H+udot/u)))
std_theta=-(1-3*cs2)*Hc*theta+cs2*k**2/(1+w)*delta+k**2*psi
print("theta'-CLASS std:", sp.simplify(thetap-std_theta))

# --- Momentum/constraint algebra (CLASS variables) ---
lam2,mu,Hc2,k2s,a2s,RPT,drho,th,psi2,phi2=sp.symbols('lam mu Hc k2 a2 RPT drho th psi phi')
mu_e=1+sp.Rational(3,2)*lam2
C=sp.Rational(3,2)*a2s/k2s*RPT+lam2*th/(2*mu_e)  # phi'+Hc psi
C0=sp.Rational(3,2)*a2s/k2s*RPT
# V_lam - V_GR given same species, V=k2 phi+3Hc C-1.5 Hc lam(th-3C)+1.5 mu a2 drho
V=k2s*phi2+3*Hc2*C-sp.Rational(3,2)*Hc2*lam2*(th-3*C)+sp.Rational(3,2)*mu_e*a2s*drho
V0=k2s*phi2+3*Hc2*C0+sp.Rational(3,2)*a2s*drho
# eliminate a2 drho using V0=0
print("V_lam given GR constraint:", sp.simplify(V.subs(drho, -(k2s*phi2+3*Hc2*C0)/(sp.Rational(3,2)*a2s))))
