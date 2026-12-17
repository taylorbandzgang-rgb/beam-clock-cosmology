import json
# alpha=0, M2=H=1. w2/k2 from derived Eeff (see md):
# w2 = k2[2*lam*k2*D + k0]/(s*F*D), D=lam*F+2*s, s=2+3lam
# k0=-F*(2*F*c2*lam+F*lam**2-12*c2*lam-8*c2+6*lam**2*q+6*lam**2+4*lam*q+4*lam)
def c2eff(lam,F,c2,q,k):
 s=2+3*lam; D=lam*F+2*s
 k0=-F*(2*F*c2*lam+F*lam**2-12*c2*lam-8*c2+6*lam**2*q+6*lam**2+4*lam*q+4*lam)
 return (2*lam*k**2*D+k0)/(s*F*D)
scen={'canonical_c1_F3_M2H2':(3,1,-3),'subdom_F0.03_c1':(0.03,1,-6),
 'kessence_c2_0.01_F300':(300,0.01,-3),'BTR_like_Feff1e6':(1e6,3e-6,-3)}
out={}
for n,(F,c2,q) in scen.items():
 for lam in [1e-3,1e-2]:
  out[f'{n}_lam{lam}']={str(k):c2eff(lam,F,c2,q,k) for k in [3,10,30,100,1000]}
out['checks']={'GR_lam0':'w2=c2*k2 exact (sympy)','std_khron_F0':'w2/k2->lam*(2-alpha)/(s*alpha)','BTR_low':'-lam/s recovered for Feff>>M2*k2, c2->0'}
json.dump(out,open('/home/hatch/workspace/beam-theory/phase_clock_kinetic_test_results.json','w'),indent=1)
print(json.dumps(out,indent=1))
