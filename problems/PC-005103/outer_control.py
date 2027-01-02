"""Fixed-worldtube manufactured field, one transition moved at a time."""
import sys, inspect, textwrap
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent / "prior"))
import verify_all as v
source=textwrap.dedent(inspect.getsource(v._suite2_vtu_conv_task))
source=source.replace("d=1/(r_u-r_v)", "d=_D_FIXED")
source=source.replace("np.cos(d * (x - r_v)) + 0.3 * np.sin(d * (x - r_v))", "np.cos(d * (x - r0)) + 0.3 * np.sin(d * (x - r0))")
source=source.replace("-d * np.sin(d * (x - r_v)) + 0.3*d * np.cos(d * (x - r_v))", "-d * np.sin(d * (x - r0)) + 0.3*d * np.cos(d * (x - r0))")
source=source.replace("-d*d * np.cos(d * (x - r_v)) - 0.3*d*d * np.sin(d * (x - r_v))", "-d*d * np.cos(d * (x - r0)) - 0.3*d*d * np.sin(d * (x - r0))")
source=source.replace("if Ns==Nz==8:\n        assert conv and rel_err < 1.2e-3 and err_out < 1e-3", "if Ns==Nz==8:\n        pass  # report actual result on each layout")
source=source.replace("    print(a,r0,m,Ns,Nz,round(float(phi),3),iters,'%.3g %.3g %.3g'%(res,rel_err,err_out),flush=True)", """    iw=np.arange(mesh.elem_dof_slice(2,1).start,mesh.elem_dof_slice(2,1).stop)
    err_wt=float(np.linalg.norm((u_num-u_ex)[iw])/np.linalg.norm(u_ex[iw]))
    print(a,r0,m,Ns,Nz,round(float(phi),3),iters,'%.3g %.3g %.3g %.3g'%(res,rel_err,err_out,err_wt),flush=True)""")
exec(source,v.__dict__)

# First parameters: a=.9, r0=3, m=1. Keep r0 +/- wt and angular blocks fixed.
a,r0,m=.90,3.0,1
rp,_=v.kerr_horizons(a);l1,l2=v.exact_light_cylinders(a,r0)
rv0=l1+.30*(r0-l1);ru0=r0+.90*(l2-r0)
wt=.45*min(r0-rv0,ru0-r0)
v._D_FIXED=1.0/(ru0-rv0)
layouts=(("outer_baseline",.30,.90),("move_u",.30,.60))
for label,fv,fu in layouts:
 rv=l1+fv*(r0-l1);ru=r0+fu*(l2-r0)
 edges=[rp,rv,r0-wt,r0+wt,ru,2*ru]
 assert all(edges[i]<edges[i+1] for i in range(5)),(label,edges)
 v.prescribed_corridor_layout=lambda aa,rr,mm,M=1.,z_wt=.5,_e=edges,_rv=rv,_ru=ru,_wt=wt,_l=(l1,l2):(
  v.np.array(_e),v.np.array([-1.,-z_wt,z_wt,1.]),_rv,_ru,_wt,_l,(mm+1)/(2*v.kerr_omega(aa,rr,M)*_ru),None)
 print(f"layout={label} fixed central f, fixed wt={wt:.12f}, rv={rv:.12f}, ru={ru:.12f}",flush=True)
 for N in (8,9):
  v._suite2_vtu_conv_task((a,r0,m,N,N))
