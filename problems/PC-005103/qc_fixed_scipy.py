"""QC: same fixed-field layouts solved with SciPy's GMRES implementation."""
import sys, inspect, textwrap
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / "prior"))
import verify_all as v
source=textwrap.dedent(inspect.getsource(v._suite2_vtu_conv_task))
source=source.replace("d=1/(r_u-r_v)","d=_D_FIXED")
source=source.replace("np.cos(d * (x - r_v)) + 0.3 * np.sin(d * (x - r_v))","np.cos(d * (x - r0)) + 0.3 * np.sin(d * (x - r0))")
source=source.replace("-d * np.sin(d * (x - r_v)) + 0.3*d * np.cos(d * (x - r_v))","-d * np.sin(d * (x - r0)) + 0.3*d * np.cos(d * (x - r0))")
source=source.replace("-d*d * np.cos(d * (x - r_v)) - 0.3*d*d * np.sin(d * (x - r_v))","-d*d * np.cos(d * (x - r0)) - 0.3*d*d * np.sin(d * (x - r0))")
source=source.replace("u_num, conv, iters, res = run_gmres(A, b, mg.as_linear_operator(), rtol=1e-10, maxiter=60)","""_counter=[0]
    def _cb(_): _counter.__setitem__(0,_counter[0]+1)
    u_num, info=spla.gmres(A,b,M=mg.as_linear_operator(),rtol=1e-10,atol=0.,restart=50,maxiter=60,callback=_cb,callback_type='legacy')
    iters=_counter[0];res=float(np.linalg.norm(b-A@u_num)/np.linalg.norm(b));conv=info==0 and res<=1e-10""")
source=source.replace("assert conv and rel_err < 1.2e-3 and err_out < 1e-3","pass")
exec(source,v.__dict__)
a,r0,m=.90,3.,1
rp,_=v.kerr_horizons(a);l1,l2=v.exact_light_cylinders(a,r0)
rv0=l1+.30*(r0-l1);ru0=r0+.90*(l2-r0)
wt=.45*min(r0-rv0,ru0-r0);v._D_FIXED=1/(ru0-rv0)
for label,fv,fu in (("baseline",.30,.90),("move_v",.60,.90)):
 rv=l1+fv*(r0-l1);ru=r0+fu*(l2-r0);edges=[rp,rv,r0-wt,r0+wt,ru,2*ru]
 v.prescribed_corridor_layout=lambda aa,rr,mm,M=1.,z_wt=.5,_e=edges,_rv=rv,_ru=ru,_wt=wt,_l=(l1,l2):(
  v.np.array(_e),v.np.array([-1.,-z_wt,z_wt,1.]),_rv,_ru,_wt,_l,(mm+1)/(2*v.kerr_omega(aa,rr,M)*_ru),None)
 print("scipy_gmres fixed-field layout="+label,flush=True)
 v._suite2_vtu_conv_task((a,r0,m,8,8))
