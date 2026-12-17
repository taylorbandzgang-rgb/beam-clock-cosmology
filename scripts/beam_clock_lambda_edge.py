import json,numpy as np
exec(open('/home/hatch/workspace/beam-theory/beam_clock_arm2.py').read().split("out={")[0])
ctrl=growth(1.0); out={}
# horizon dispersion params from B: d0=1e-5 c2~5e-6, F
import json as J; b=J.load(open('/home/hatch/workspace/beam-theory/phase_clock_b_results.json'))
print(b.keys())
F=b['0.01']['F_M02H2'] if '0.01' in b else None; c2=b['0.01']['c2']
for lam in [1e-3,2e-3,3e-3,4e-3,5e-3,1e-2]:
 mu=1+1.5*lam; s=growth(mu); r={'mu':mu}
 for z in [0,.5,1,2]:
  a=1/(1+z); D,V=s.sol(np.log(a)); D0,V0=ctrl.sol(np.log(a))
  r[f'z{z}']={'D_ratio':float(D/D0),'fsigma8_ratio':float(V/V0)}
 D=r['z0']['D_ratio']; sig=.81102*D
 s_=2+3*lam; ks=np.logspace(-2,3,5000); om2=ks**2*(c2-lam/s_+2*lam*ks**2/(s_*F))
 neg=ks[om2<0]
 r.update(sigma8=sig,S8=float(sig*np.sqrt(Om/.3)),lensing_power_z2=float((mu*r['z2']['D_ratio'])**2),
  Gamma_max_H=float(np.sqrt(max(0,-om2.min()))),k_neg_max_H=float(neg.max()) if len(neg) else 0,
  sigma8_shift_sigma_Planck=float((sig-.81102)/.006),S8_shift_sigma=float((sig-.81102)*np.sqrt(Om/.3)/.013),
  lensing_shift_sigma_2p5pct=float(((mu*r['z2']['D_ratio'])**2-1)/.025))
 out[str(lam)]=r
json.dump(out,open('/home/hatch/workspace/beam-theory/beam_clock_lambda_edge.json','w'),indent=1)
for k,v in out.items(): print(k,round(v['sigma8'],4),round(v['S8'],4),round(v['z0']['D_ratio'],4),round(v['lensing_power_z2'],4),round(v['Gamma_max_H'],4),round(v['k_neg_max_H'],2),round(v['sigma8_shift_sigma_Planck'],2),round(v['lensing_shift_sigma_2p5pct'],2))
