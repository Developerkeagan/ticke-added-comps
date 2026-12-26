"""The vertical Short: episode 1's own scenes, filmed again upright.  SB_SIZE=720x1280 python kit/film.py episodes/01-short/shots.py <shot>
Each line: new name, episode shot, when it starts, lens factor, sideways and upward frame shift, frames per second."""
import film,os,importlib.util
film.SHOTS.clear();_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../01/shots.py');_s=importlib.util.spec_from_file_location('ep01',_p);E=importlib.util.module_from_spec(_s);_s.loader.exec_module(E);A=dict(film.SHOTS);film.SHOTS.clear()
def re(name,src,at,k=1,sx=0,sy=0,fps=None):
    q=dict(A[src]);f0=q['f']
    def f(T):
        up=f0(T);c=film.bpy.context.scene.camera.data;m=[None]
        def u(t,T):
            up(t,T)
            if c.lens!=m[0]:m[0]=c.lens=c.lens*k
            c.shift_x=sx;c.shift_y=sy
        u.stateful=getattr(up,'stateful',False);return u
    q.update(f=f,name=name,at=at,fps=fps or q['fps']);film.SHOTS[name]=q
re('v01','f07','start')
re('v02','h01','s2-.2')
re('v03','g05','s2+2.6')
re('v04','h02','s2+4.8')
re('v05','g10','s3-.2')
re('v06','h07','s4-.4')
re('v07','h08','s4+1.4')
re('v08','h13','s4+3.4')
re('v09','h10','s4+5.2')
re('v10','i01','s5+.7')
re('v11','i09b','s5+2.4')
re('v12','j02','s6-.2')
re('v13','j11','s6+2.4')
re('v14','j14','s6+4.0')
re('v15','j24','s7-.1')
re('v16','j32','s7+2.6')
re('v17','k10','s8-.1')
re('v18','k09','s8+1.6')
re('v19','k18','s9-.2')
re('v20','i10','s10-.2')
re('v21','k21','s10+2.7')
