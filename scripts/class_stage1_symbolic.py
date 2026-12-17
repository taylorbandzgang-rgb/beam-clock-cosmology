import sympy as sp, json
t,x,eps,k=sp.symbols('t x eps k', real=True)
a=sp.Function('a')(t); ph=sp.Function('phi')(t)
# perturbations as functions t times cos kx (pi,A,psi amplitudes)
A=sp.Function('A')(t)*sp.cos(k*x); psi=sp.Function('psi')(t)*sp.cos(k*x); pi=sp.Function('pi')(t)*sp.cos(k*x)
Phi=ph+eps*pi
# metric diag -(1+2eA), a2(1-2e psi) x3 (x only dep, y z same)
gtt=-(1+2*eps*A); gxx=a**2*(1-2*eps*psi)
gitt=1/gtt; gixx=1/gxx
dPhi=[sp.diff(Phi,t),sp.diff(Phi,x)]
norm2=-(gitt*dPhi[0]**2+gixx*dPhi[1]**2)  # -(dPhi)^2
s=sp.sqrt(norm2)
u_low=[-dPhi[0]/s,-dPhi[1]/s]
u_up=[gitt*u_low[0],gixx*u_low[1]]
sqrtmg=sp.sqrt(-gtt*gxx**3)
divu=(sp.diff(sqrtmg*u_up[0],t)+sp.diff(sqrtmg*u_up[1],x))/sqrtmg
def lin(expr):
    e=sp.series(expr,eps,0,2).removeO()
    return sp.expand(e.coeff(eps,0)), sp.simplify(sp.expand(e.coeff(eps,1)))
d0,d1=lin(divu)
print("divu0=",sp.simplify(d0))
print("divu1=",sp.simplify(d1.rewrite(sp.cos)))
# X and P(X) stress: X=-(dPhi)^2/2
X=norm2/2
x0,x1=lin(X); print("X0=",sp.simplify(x0)); print("dX=",sp.simplify(x1))
for i,u in enumerate(u_low):
    print(f"u{i} lin=",lin(u))
json.dump({"divu0":str(sp.simplify(d0)),"divu1":str(sp.simplify(d1)),"X0":str(sp.simplify(x0)),"dX":str(sp.simplify(x1))},open('/home/hatch/workspace/beam-theory/class_stage1_symbolic.json','w'),indent=1)
