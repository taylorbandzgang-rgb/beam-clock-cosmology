import numpy as np
B='/home/hatch/workspace/beam-theory/class-beam/output/'
def cl(n,lensed=False):
 d=np.loadtxt(B+n+('_00_cl_lensed.dat' if lensed else '_00_cl.dat'))
 return d
Q,L0,LC=cl('s5lamqs'),cl('s5lam0'),cl('s5lcdm')
names={1:'TT',2:'EE',3:'TE',5:'phiphi'}
def at(d,l,c): return d[d[:,0]==l, c][0]
print("== unlensed % shifts: lamQS/lam0 | lamQS/LCDM | lam0/LCDM")
for c in [1,2,5]:
 print(names[c])
 for l in [2,5,10,20,30,50,100,220,500,800,1000,1500,2000]:
  q,a,b=at(Q,l,c),at(L0,l,c),at(LC,l,c)
  print(f" l={l:5d} {100*(q/a-1):+7.3f} {100*(q/b-1):+7.3f} {100*(a/b-1):+7.3f}   CV_fsky.7/l={100*np.sqrt(2/((2*l+1)*0.7)):.2f}%")
print("TE: delta(lam-lam0)/sqrt(TT*EE)_lam0 % and % shift where |TE| not tiny")
for l in [10,50,100,150,300,500,800,1000,1500]:
 q,a=at(Q,l,3),at(L0,l,3); s=np.sqrt(at(L0,l,1)*at(L0,l,2))
 print(f" l={l} dTE/sqrt(TTEE)={100*(q-a)/s:+.3f}%  TE shift={100*(q/a-1) if a!=0 else 0:+.3f}%  TE/sqrt={a/s:+.3f}")
print("\n== bin-averaged % shift lamQS/lam0 (mean of Cl ratio-1), CV of bin fsky=.7")
for lo,hi in [(2,30),(31,100),(101,300),(301,700),(701,1200),(1201,2000)]:
 m=(Q[:,0]>=lo)&(Q[:,0]<=hi); ls=Q[m,0]
 cv=100*np.sqrt(2/(0.7*np.sum(2*ls+1)))  # amplitude-like CV if shift coherent
 out=[]
 for c in [1,2,5]:
  r=Q[m,c]/L0[m,c]-1; out.append(f"{names[c]} mean {100*r.mean():+.3f}% range[{100*r.min():+.2f},{100*r.max():+.2f}]")
 print(f"l {lo}-{hi}: "+" | ".join(out)+f" | CV_amp {cv:.3f}%")
print("\n== chi2-like CV-only (fsky=.7, diagonal, unlensed TT, l=2..2000): sum (2l+1)fsky/2*(dC/C)^2")
for n,X,Y in [('lamQS vs lam0',Q,L0),('lamQS vs LCDM',Q,LC),('lam0 vs LCDM',L0,LC)]:
 for c in [1,2,5]:
  m=(X[:,0]>=2)&(X[:,0]<=2000); ls=X[m,0]; r=X[m,c]/Y[m,c]-1
  print(f"{n} {names[c]} dchi2_CV={np.sum((2*ls+1)*0.7/2*r**2):.1f}  (l<=800: {np.sum(((2*ls+1)*0.7/2*r**2)[ls<=800]):.1f})")
print("\n== TT peaks (unlensed, local max of l(l+1)Cl)")
for n,d in [('lamQS',Q),('lam0',L0),('LCDM',LC)]:
 l=d[:,0]; t=d[:,1]; pk=[int(l[i]) for i in range(1,len(l)-1) if t[i]>t[i-1] and t[i]>t[i+1] and 100<l[i]<1500]
 print(n,pk[:6], [f"{at(d,p,1):.4e}" for p in pk[:3]])
print("\n== lensed TT/EE % lamQS/lam0, lamQS/LCDM")
Ql,Al,Bl=cl('s5lamqs',True),cl('s5lam0',True),cl('s5lcdm',True)
print('lensed cols',Ql.shape)
for c in [1,2]:
 for l in [30,220,500,1000,1500,2000]:
  print(names[c],l,f"{100*(at(Ql,l,c)/at(Al,l,c)-1):+.3f}%",f"{100*(at(Ql,l,c)/at(Bl,l,c)-1):+.3f}%")
