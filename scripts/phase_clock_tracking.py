import json, math
out={}
def disp(c2,F,lam,kH): # F in M0^2 H^2, omega^2/k^2 approx audit formula
    s=2+3*lam; return c2-lam/s+2*lam*kH**2/(s*F)
# healthy F window: positive at k>=H? if c2>lam/s any F positive (k4 term +). If c2<, need F < 2 lam k2/(s(lam/s-c2))
rows=[]
cands=[]
# P=X^n: w=c2=1/(2n-1), F=(e+p)/c2, e=3*Omega (M2H2 units, approx s/2 factor ignored stated)
for n,Om in [(2,1e-4),(3,1e-4),(5,0.001),(10,0.01),(10,0.005),(20,0.01),(50,0.01)]:
    w=1/(2*n-1); c2=w; e=3*Om; F=e*(1+w)/c2
    rec_ratio_matter=(Om/0.3138)*1100**(3*w)  # rho_c/rho_m at rec
    bbn_ratio_rad=(Om/9.2e-5)*(1e9)**(3*(1+w)-4)
    cands.append(dict(name=f"P=X^{n}",n=n,Omega0=Om,w=w,c2=c2,F_M2H2=F,rec_clock_over_matter=rec_ratio_matter,bbn_clock_over_rad=bbn_ratio_rad,
      disp_lam01={str(k):disp(c2,F,0.01,k) for k in [1,3,10,100,1000]},
      disp_lam001={str(k):disp(c2,F,0.001,k) for k in [1,3,10,100]}))
# canonical stiff
for Om in [9e-24,1e-10,0.01]:
    w=1;c2=1;F=3*Om*2
    cands.append(dict(name="canonical stiff",Omega0=Om,w=1,c2=1,F_M2H2=F,bbn_clock_over_rad=(Om/9.2e-5)*1e18,disp_lam01={str(k):disp(1,F,0.01,k) for k in [1,10,100]}))
# ghost condensate nearby: F~16, c2~0 to 0.01, w~-1+eps
for c2,F in [(0,16),(0.001,16),(0.01,4)]:
    cands.append(dict(name="ghost-condensate nearby DE",Omega0=0.686,w=-0.99,c2=c2,F_M2H2=F,rec_clock_over_matter=(0.686/0.3138)*1100**(-2.97),disp_lam01={str(k):disp(c2,F,0.01,k) for k in [1,3,10,100]},disp_lam001={str(k):disp(c2,F,0.001,k) for k in [1,3,10,100]}))
# DBI ultrarelativistic: c2<<1, w=-c2 approx? DBI p=-sqrt, w=-(1-2fX) = -c2? c_s^2=1-2fX, w=-c_s^2
for c2,Om in [(0.1,0.01),(0.01,0.01)]:
    w=-c2; F=3*Om*(1+w)/c2
    cands.append(dict(name="DBI-like",Omega0=Om,w=w,c2=c2,F_M2H2=F,rec_clock_over_matter=(Om/0.3138)*1100**(3*w),disp_lam01={str(k):disp(c2,F,0.01,k) for k in [1,10,100]}))
out['candidates']=cands
out['healthy_rule']="c2>lam/(2+3lam): all F>0 positive gradient; c2 below: F<2 lam k^2/(s(lam/s-c2)) i.e. F bounded ABOVE"
out['lam_s']={str(l):l/(2+3*l) for l in [0.001,0.01]}
print(json.dumps(out,indent=1))
json.dump(out,open('/home/hatch/workspace/beam-theory/phase_clock_tracking_results.json','w'),indent=1)
