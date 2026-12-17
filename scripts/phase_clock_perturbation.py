import numpy as np, json
# ADM unitary-gauge (Phi=Phi(t), spatial gauge A=0) quadratic, lapse/shift eliminated
# H=0 leading subhorizon matrices derived symbolically (see audit); units M0=1,H0=1
# m2 r0^2 = rho_Psi/2 = 3*0.2645/2 ; m/H illustrative 1e3,1e6 (real m>>H; c2low m-independent)
out={}
for lam in [1e-3,1e-2]:
 for alp in [0.0,1e-7]:
  for m in [1e3,1e6]:
   mr2=3*0.2645/2; r0=np.sqrt(mr2)/m; rows=[]
   for k in [1,10,100,1000,10000]:
    den=alp*k**2+2*mr2; K=np.diag([(6*lam+4)/lam,2.0])
    P=np.array([[2*(alp*k**4-2*k**4+10*k**2*mr2-8*mr2**2)/den,8*m**2*r0*(k**2-2*mr2)/den],
                [8*m**2*r0*(k**2-2*mr2)/den,2*(-alp*k**4-2*k**2*mr2-8*m**2*mr2)/den]])
    w=np.sort(np.linalg.eigvals(-np.linalg.inv(K)@P).real)
    rows.append(dict(k_over_H=k,omega2_low=float(w[0]),omega2_high=float(w[1]),c2_low=float(w[0]/k**2),
                     growth_rate_over_H=float(np.sqrt(-w[0])) if w[0]<0 else 0.0,kinetic_C=float(K[0,0])))
   out[f"lam{lam}_alp{alp}_m{m:g}"]=rows
out['analytic_c2_low']={str(l):-l/(2+3*l) for l in [1e-3,1e-2]}
out['friedmann_factor']={str(l):1+1.5*l for l in [1e-3,1e-2]}
json.dump(out,open('/home/hatch/workspace/beam-theory/phase_clock_perturbation_results.json','w'),indent=1)
print(json.dumps(out['analytic_c2_low'])); print(out['lam0.01_alp0.0_m1e+06'])
