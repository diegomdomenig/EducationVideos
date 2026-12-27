"""boxes.py scene.py Class: every quarter second, do texts, flags, beads and the bar cover each other or leave the frame?"""
import sys, pathlib, tempfile
f,cls=sys.argv[1:3]; sys.path[:0]=[str(pathlib.Path(f).resolve().parent),"tools"]
from manim import *
config.dry_run=True; config.frame_rate=8; config.verbosity="ERROR"; config.progress_bar="none"; config.disable_caching=True; config.media_dir=tempfile.mkdtemp()
import kit, countdown_tree as ct
def fresh(self,dt=0.): self.time+=dt; return self
ct.Painted.fresh=fresh
from manim.renderer.cairo_renderer import CairoRenderer
from itertools import combinations
seen={}
def box(m): return (m.get_left()[0],m.get_bottom()[1],m.get_right()[0],m.get_top()[1])
def units(m,out):
    if isinstance(m,Text):
        o=max([s.get_fill_opacity() for s in m.family_members_with_points()] or [0]); 
        if o>.45: out.append((m.text.strip("x") if False else m.text,box(m),m.z_index,"text"))
        return
    if isinstance(m,VGroup) and len(m)>1 and isinstance(m[0],RoundedRectangle) and any(isinstance(q,Text) for q in m.get_family()):
        if m[0].get_fill_opacity()>.45: out.append(("[%s]"%" ".join(q.text for q in m.get_family() if isinstance(q,Text)),box(m[0]),m[0].z_index,"flag"))
        return
    for s in m.submobjects: units(s,out)
def check(scene,t):
    u=[]
    for m in scene.mobjects:
        if isinstance(m,kit.Wire) and m["a"]>.5:
            for i in range(m.n):
                if m[f"v{i}"]>.5: x,y=m.at(i)[:2]; r=m["r"]*m["Z"]*.93; u.append((f"bead{i}",(x-r,y-r,x+r,y+r),0,"bead"))
            if m["bar"]>.5: u.append(("BAR",(-m.barw/2,m["by"]-m["bh"]/2,m.barw/2,m["by"]+m["bh"]/2),0,"bar"))
            if m["br"]>.5: a,b=sorted(m.x(i) for i in m.pair); y=m["y"]+m["bdy"]; u.append(("BRACKET",(a,y-.06,b,y+.06),0,"br"))
            for t0,d,i,q,_ in m.kicks:
                if 0<=m.time-t0<d*.8: y=m["y"]+m["Z"]+.25; x=m.x(i); u.append((f"ARROW{i}",(min(x,x+q),y-.31,max(x,x+q),y+.31),0,"kick"))
        elif isinstance(m,kit.Crowd) and m["a"]>.5: u.append(("CROWD",(-6.6,m["y"],6.6,m["y"]+m["h"]*.95),0,"crowd"))
        elif not isinstance(m,ct.Painted): units(m,u)
    if any(q[2]>=24 and q[3]=="text" for q in u): u=[q for q in u if q[2]>=24 and q[2]<30]
    for n,b,z,k in u:
        if k in("text","flag") and (b[0]<-6.98 or b[2]>6.98 or b[1]<-3.95 or b[3]>3.93): seen.setdefault((n,"FRAME"),[]).append((t,"%.2f %.2f %.2f %.2f"%b))
    for p,q in combinations(u,2):
        if not({p[3],q[3]}&{"text","flag"}): continue
        dx=min(p[1][2],q[1][2])-max(p[1][0],q[1][0]); dy=min(p[1][3],q[1][3])-max(p[1][1],q[1][1])
        if dx>.03 and dy>.03:
            if "bar" in(p[3],q[3]) and dy>.28 : continue
            if "illustration" in (p[0]+q[0]) and "CROWD" in (p[0],q[0]): continue
            seen.setdefault((p[0],q[0]),[]).append((t,"%.2fx%.2f"%(dx,dy)))
def render(self,scene,time,moving): check(scene,self.time); self.time+=1/config.frame_rate
CairoRenderer.render=render
import importlib; mod=importlib.import_module(pathlib.Path(f).stem); getattr(mod,cls)().render()
for (a,b),v in seen.items(): print(f"{v[0][0]:6.1f}-{v[-1][0]:5.1f} n={len(v):3d}  {a} | {b}  {max(v,key=lambda q:q[1])[1]}")
