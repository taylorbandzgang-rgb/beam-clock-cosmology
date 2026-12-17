import json, numpy as np
from scipy.integrate import solve_ivp, quad
n=20; w=1/(2*n-1); c2=w; c=np.sqrt(c2); Om_m=0.3138; Om_r=9.20e-5; Om_b=0.0493; H0=67.36
Oc=0.01
res={}
# Cutoff: units H0. e+p = (1+w)*Oc*3 M^2 H0^2 (Gc approx, factors stated)
ep = (1+w)*Oc*3  # in M^2 H0^2
M_over_H = 2.435e27/1.44e-33  # reduced Planck eV / H0 eV approx
# e^{1/4}/H = ep^{1/4} * sqrt(M/H)
e14 = ep**0.25*np.sqrt(M_over_H)
# cubic coeffs derived in md: a_dot3=1.014/sqrt(ep_dim), b=0.078/sqrt(ep); isotropic rescaling
a_iso=1.014*c**-1.5; b_iso=0.078*c**-3.5  # times 1/sqrt(e+p)
Lam_a=e14/np.sqrt(a_iso); Lam_b=e14/np.sqrt(b_iso)
res['cutoff']={'w':w,'c_phi':c,'e_plus_p_M2H2':ep,'F_M2H2':ep/c2,'e14_over_H0':e14,
 'Lambda_dot3_over_H0':Lam_a,'Lambda_dot_grad2_over_H0':Lam_b,
 'Lambda_min_eV':min(Lam_a,Lam_b)*1.44e-33,'k100H0_ratio':min(Lam_a,Lam_b)/100}
# khronometric cubic estimate: coeff M^2 lam/F^{3/2} operator (grad2 pi)(grad pi)^2, pi=psi/sqrtF
# naive scale k where coeff*k^3 ~1 (operator dim7 coeff mass^-3) in H units: coeff*H^3 = lam/( (F/M2H2)^{3/2} * M/H )
for lam in [1e-3,1e-2]:
    F=ep/c2; coeff=lam/(F**1.5*M_over_H)  # *H^3? coeff_mass-3 *H^3 dimensionless
    kstrong=coeff**(-1/3)
    res[f'khron_cubic_lam{lam}']={'k_strong_over_H0_naive':kstrong,'F':F}
    # dispersion
    s=2+3*lam
    res[f'disp_lam{lam}']={str(k): float(c2-lam/s+2*lam*k*k/(s*F)) for k in [1,10,100,1000]}

def model(kind,lam=0.0):
    # fractions today wrt H0 fixed; flat
    if kind=='lcdm': m,clk=Om_m,0.0
    elif kind=='fixed': m,clk=Om_m,Oc
    elif kind=='refit':
        # reduce CDM so m+clk*a^{-3w} at a_rec equals Om_m (matter-like density at rec)
        arec=1/1091; clk=Oc; m=Om_m-Oc*arec**(-3*w)
    L=1-m-clk-Om_r
    return m,clk,L
def E(a,kind):
    m,clk,L=model(kind); return np.sqrt(Om_r*a**-4+m*a**-3+clk*a**(-3*(1+w))+L)
def rs(kind):
    # sound horizon to z_drag 1059.93 (CAMB G3), cs baryon-photon, c=299792.458 km/s
    Obh2=0.02237; T=2.7255
    def f(a):
        R=31500*Obh2/(T/2.7)**4*a  # standard approx 3rho_b/4rho_g
        cs=299792.458/np.sqrt(3*(1+R))
        return cs/(a*a*H0*E(a,kind))
    return quad(f,1e-8,1/1060.93,limit=300)[0]
def DA(kind,z=1089.91):
    return 299792.458/H0*quad(lambda a:1/(a*a*E(a,kind)),1/(1+z),1)[0]/(1+z)
def growth(kind,lam):
    m,clk,L=model(kind)
    # delta'' + (2+dlnH/dlna)delta' -1.5*(GN/Gc)*Om_m(a) delta=0, x=lna, clock smooth subhorizon
    GN_Gc=1+1.5*lam
    def rhs(x,y):
        a=np.exp(x); e=E(a,kind)
        # dlnE/dlna numeric
        h=1e-4; d=(np.log(E(a*np.exp(h),kind))-np.log(E(a*np.exp(-h),kind)))/(2*h)
        Oma=m*a**-3/e**2
        return [y[1],-(2+d)*y[1]+1.5*GN_Gc*Oma*y[0]]
    sol=solve_ivp(rhs,[np.log(1/200),0],[1/200,1/200],dense_output=True,rtol=1e-9,atol=1e-12)
    out={}
    for z in [0,0.5,1.0]:
        x=np.log(1/(1+z)); d,dp=sol.sol(x); out[str(z)]={'D':float(d),'f':float(dp/d)}
    return out
base_rs,base_DA=rs('lcdm'),DA('lcdm'); base_g=growth('lcdm',0)
res['lcdm']={'r_drag_Mpc':base_rs,'DA_star_Mpc':base_DA,'growth':base_g}
for kind in ['fixed','refit']:
 for lam in [1e-3,1e-2]:
    g=growth(kind,lam); m,clk,L=model(kind)
    # normalize D today? f sigma8 shift if primordial fixed: f*D ratio; if sigma8 today fixed: f ratio
    res[f'{kind}_lam{lam}']={'Omega_m':m,'Omega_L':L,'r_drag_shift_pct':(rs(kind)/base_rs-1)*100,
     'DA_shift_pct':(DA(kind)/base_DA-1)*100,'theta_shift_pct':((rs(kind)/DA(kind))/(base_rs/base_DA)-1)*100,
     'growth':g,
     'fsigma8_primordial_shift_pct':{z:(g[z]['f']*g[z]['D']/(base_g[z]['f']*base_g[z]['D'])-1)*100 for z in g},
     'f_shift_pct':{z:(g[z]['f']/base_g[z]['f']-1)*100 for z in g}}
# fractions
for name,z in [('BBN',1e9),('rec',1090),('eq',3408)]:
    a=1/(1+z); clk=Oc*a**(-3*(1+w)); tot=E(a,'fixed')**2
    res[f'frac_{name}']={'clock_fraction':clk/tot,'clock_over_matter':clk/(Om_m*a**-3),'clock_over_radiation':clk/(Om_r*a**-4)}
# Gc uniform: H shift at fixed physical densities/local G
res['Gc']={str(l):{'H_shift_pct':((1+1.5*l)**-0.5-1)*100,'DeltaNeff_equiv_approx':-0.134*0+ ((1+1.5*l)**-1-1)/0.2271* (1+0.2271*3.044)/1 } for l in [1e-3,1e-2]}
print(json.dumps(res,indent=1))
json.dump(res,open('/home/hatch/workspace/beam-theory/phase_clock_audit2_results.json','w'),indent=1)
