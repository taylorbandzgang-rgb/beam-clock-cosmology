import json, math
# Units eV. Reduced Planck, H0 from G3 scaffold 67.36 km/s/Mpc
M=2.435e27; H0=67.36*1e3/3.085677581e22*6.582119569e-16  # eV
rho_crit=3*M*M*H0*H0; Omega_c=0.1200/(0.6736**2); rho_psi=Omega_c*rho_crit
# rotating equilibrium Phi_dot~m, energy ~2 rho0^2 omega^2
rho0_omega=math.sqrt(rho_psi/2)
out={"H0_eV":H0,"rho_crit_eV4":rho_crit,"Omega_Psi":Omega_c,"rho_Psi_eV4":rho_psi,"rho0_omega_eV2":rho0_omega,"grid":{}}
for lam in [0,1e-3,1e-2]:
  d={"Gc_factor_3M2H2_over_rho":1+1.5*lam,"H_shift_frac":(1+1.5*lam)**-0.5-1}
  if lam>0:
    kstar=math.sqrt(2)*rho0_omega/(M*math.sqrt(lam)) # eV, c_s^2=1+(k/k*)^2 alpha=0
    d.update(k_star_eV=kstar,k_star_over_H0=kstar/H0,
      cs2_at_k_100H0=1+(100*H0/kstar)**2,
      cs2_at_1Mpc=1+((6.582119569e-16*3e8/3.085677581e22)/kstar)**2)
  out["grid"][str(lam)]=d
# alpha=1e-7 kinetic crossover: M^2 alpha k^2/(2 omega^2)=rho0^2 => k = sqrt2 rho0 omega/(M sqrt alpha)
out["alpha_1e-7_kinetic_crossover_over_H0"]=math.sqrt(2)*rho0_omega/(M*math.sqrt(1e-7))/H0
out["cs2_UV_alpha1e-7_lambda1e-2"]=1e-2/1e-7
out["rho0_over_M_examples"]={}
for m_eV in [1e-22,1e-12,1.0,1e9]:
  rho0=rho0_omega/m_eV; out["rho0_over_M_examples"][str(m_eV)]={"rho0_eV":rho0,"rho0_over_M":rho0/M}
print(json.dumps(out,indent=2))
json.dump(out,open("/home/hatch/workspace/beam-theory/phase_clock_audit1_results.json","w"),indent=2)
