"""Vectorise blurry bank figures: specs are in the ORIGINAL image's pixel coordinates, so the redraw can be
overlaid on the scan for checking. build() writes bank/svgs.js (window.SVGF[hash] = svg markup)."""
import json,os,re
import numpy as np
from PIL import Image,ImageDraw
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def img(h):return Image.open(f'{ROOT}/bank/f/{h}.webp').convert('L')
def profile(h):
    a=255-np.asarray(img(h),float);return a.sum(0),a.sum(1)
def peaks(p,thr=0.5,gap=3):
    m=p.max();idx=[i for i in range(len(p)) if p[i]>=thr*m];out=[];cur=[]
    for i in idx:
        if cur and i-cur[-1]>gap:out.append(sum(cur)/len(cur));cur=[]
        cur.append(i)
    if cur:out.append(sum(cur)/len(cur))
    return out
def ruler(h,scale=3,path=None):
    im=img(h).convert('RGB');W,H=im.size;im=im.resize((W*scale,H*scale),Image.LANCZOS);d=ImageDraw.Draw(im)
    for x in range(0,W,10):
        d.line([(x*scale,0),(x*scale,8 if x%50 else 18)],fill='red')
        if x%50==0:d.text((x*scale+2,18),str(x),fill='red')
    for y in range(0,H,10):
        d.line([(0,y*scale),(8 if y%50 else 18,y*scale)],fill='blue')
        if y%50==0:d.text((20,y*scale-5),str(y),fill='blue')
    im.save(path or f'/tmp/w/r_{h}.png');return im.size
# ---- svg pieces
INK='currentColor'
_EMW=None
def emw(h):
    global _EMW
    if _EMW is None:
        m=open(f'{ROOT}/bank/meta.js',encoding='utf-8').read();_EMW={}
        for hh,w in re.findall(r'⟦f:([0-9a-f]+):([\d.]+):[\d.]+⟧',m):_EMW.setdefault(hh,float(w))
    return _EMW.get(h,10)
def svg(h,body,W=None,H=None):
    if W is None:W,H=img(h).size
    k=emw(h)*17/W          # display px per viewBox unit
    f=max(1,1.0/k) if k<1.0 else 1
    body=re.sub(r'font-size="([\d.]+)"',lambda m:'font-size="%.1f"'%(float(m.group(1))*f),body)
    if k<1:body=re.sub(r'stroke-width="([\d.]+)"',lambda m:'stroke-width="%.2f"'%(float(m.group(1))*min(1.5,1/k**.5)),body)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="sv" role="img">{body}</svg>'
def line(x1,y1,x2,y2,w=1,c=INK,extra=''):return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {extra}/>'
def text(x,y,t,size=11,anchor='middle',style='',rot=None):
    tr=f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-family="Georgia,serif" fill="{INK}" {('style="'+style+'"') if style else ''}{tr}>{t}</text>'
def grid(x0,x1,y0,y1,xs,ys,c='#9aa',w=.6):
    """xs, ys: lists of pixel positions of vertical/horizontal grid lines"""
    return ''.join(line(x,y0,x,y1,w,c) for x in xs)+''.join(line(x0,y,x1,y,w,c) for y in ys)
def axes(ox,oy,x0,x1,y0,y1,arrow=True):
    b=line(x0,oy,x1,oy,1.6)+line(ox,y0,ox,y1,1.6)
    if arrow:
        b+=f'<path d="M{x1+1:.1f} {oy:.1f}l-6 -3v6z M{ox:.1f} {y0-1:.1f}l-3 6h6z" fill="{INK}"/>'
    return b
def dot(x,y,r=2.6):return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{INK}"/>'
def poly(pts,w=1.8,c=INK,fill='none'):return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def clipped(body,x0,y0,x1,y1,cid):return f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></clipPath><g clip-path="url(#{cid})">{body}</g>'

# ---- data-coordinate charts
def fmt(v):
    s=('%g'%v);return s.replace('-','−')
def chart(h,xr,yr,xg=None,yg=None,xl=(),yl=(),title=None,xlabel=None,ylabel=None,style='box',
          lines=(),pts=(),poly_=(),curves=(),bars=(),texts=(),ptr=3.4,lw=1.9,extra='',ml=None,mb=None,mt=None,mr=None,xfmt=None,yfmt=None,xlr=None,minor=None,xrot=None):
    W0,H0=img(h).size;S=300/H0;W,H=W0*S,300
    ml=ml if ml is not None else ((46+18*ylabel.count('\n')) if ylabel else (46 if style=='box' else 22))
    mb=mb if mb is not None else ((40+18*xlabel.count('\n')) if xlabel else (40 if style=='box' else 22))
    mt=mt if mt is not None else ((28+18*title.count('\n')) if title else 14)
    mr=mr if mr is not None else 18
    x0,x1,y0,y1=ml,W-mr,mt,H-mb
    X=lambda v:x0+(v-xr[0])/(xr[1]-xr[0])*(x1-x0)
    Y=lambda v:y1-(v-yr[0])/(yr[1]-yr[0])*(y1-y0)
    b=''
    def steps(g,r):
        n=int(round((r[1]-r[0])/g));return [r[0]+i*g for i in range(n+1)]
    if xg:b+=''.join(line(X(v),y0,X(v),y1,.7,'#8a8f95') for v in steps(xg,xr))
    if yg:b+=''.join(line(x0,Y(v),x1,Y(v),.7,'#8a8f95') for v in steps(yg,yr))
    inner=''
    for (a,c,d,e) in lines:   # infinite-ish lines through two data points, clipped to plot
        t=1000;dx,dy=d-a,e-c;n=(dx*dx+dy*dy)**.5
        inner+=line(X(a-dx/n*t),Y(c-dy/n*t),X(d+dx/n*t),Y(e+dy/n*t),lw)
    for P,kw in poly_:inner+=poly([(X(a),Y(c)) for a,c in P],**kw)
    for f,lo,hi,n in curves:
        inner+=poly([(X(lo+(hi-lo)*i/n),Y(f(lo+(hi-lo)*i/n))) for i in range(n+1)],lw)
    for (x,y) in pts:inner+=dot(X(x),Y(y),ptr)
    for (x,lo,hi,wid) in bars:inner+=f'<rect x="{X(x)-wid:.1f}" y="{Y(hi):.1f}" width="{2*wid:.1f}" height="{Y(lo)-Y(hi):.1f}" fill="#8f8f8f" stroke="{INK}" stroke-width="1"/>'
    b+=clipped(inner,x0,y0,x1,y1,'c'+h[:6])
    if style=='box':
        b+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{INK}" stroke-width="1.3"/>'
        xa,ya=x0,y1
    else:
        ox=X(0) if xr[0]<=0<=xr[1] else x0;oy=Y(0) if yr[0]<=0<=yr[1] else y1
        b+=axes(ox,oy,x0-4,x1+6,y0-6,y1+4);xa,ya=ox,oy
    xf=xfmt or fmt;yf=yfmt or fmt
    for v in xl:
        lab=xf(v) if not isinstance(v,str) else v
        b+=line(X(v),ya,X(v),ya+4,1)+(text(X(v)+4,ya+14,lab,11,'end',rot=-45) if xrot else text(X(v),ya+(16 if style=='box' else 14),lab,11))
    for v in yl:
        b+=line(xa-4,Y(v),xa,Y(v),1)+text(xa-7,Y(v)+4,yf(v),11,'end')
    if title:
        tl=title.split('\n')
        for i,t in enumerate(tl):b+=text((x0+x1)/2,16+i*18,t,12.5,style='font-weight:600')
    if xlabel:
        xl_=xlabel.split('\n')
        for i,t in enumerate(xl_):b+=text((x0+x1)/2,H-6-(len(xl_)-1-i)*18,t,12)
    if ylabel:
        yl_=ylabel.split('\n')
        for i,t in enumerate(yl_):b+=text(11+i*18,(y0+y1)/2,t,12,rot=-90)
    if style!='box':b+=text(x1+4,ya+14,'<tspan font-style="italic">x</tspan>',12)+text(xa+11,y0-1,'<tspan font-style="italic">y</tspan>',12)
    for (x,y,t,*r) in texts:b+=text(X(x),Y(y),t,*(r or []))
    return svg(h,b+extra,W,H)

SPECS={}
def fig(h):
    def deco(f):SPECS[h]=f;return f
    return deco
def build(out=f'{ROOT}/bank/svgs.js'):
    import importlib,glob
    for p in sorted(glob.glob(f'{os.path.dirname(os.path.abspath(__file__))}/specs_*.py')):
        importlib.import_module(os.path.basename(p)[:-3])
    d={h:f() for h,f in SPECS.items()}
    open(out,'w',encoding='utf-8').write('/* Redrawn figures (tools/svgfig). Keyed by figure hash. */\nwindow.SVGF='+json.dumps(d,ensure_ascii=False)+';\n')
    return d
def sheet(hs,path,d=None):
    """side-by-side: original | redraw (needs playwright)"""
    from playwright.sync_api import sync_playwright
    d=d or {h:SPECS[h]() for h in hs}
    def row(h):
        w=img(h).size[0]*1.2;sv=d[h];ov=sv.replace('class="sv"','style="width:100%;height:100%;opacity:.8" class="sv"')
        u=f'file://{ROOT}/bank/f/{h}.webp'
        return (f'<div style="display:flex;gap:16px;margin:8px;align-items:flex-start"><div style="font:11px monospace;width:80px">{h[:8]}</div>'
                f'<img src="{u}" style="width:{w}px"><div style="width:{w}px">{sv}</div>'
                f'<div style="position:relative;width:{w}px"><img src="{u}" style="width:100%;opacity:.45"><div style="position:absolute;inset:0">{ov}</div></div></div>')
    rows=''.join(row(h) for h in hs)
    open('/tmp/w/sheet.html','w',encoding='utf-8').write(f'<meta charset="utf-8"><body style="background:#fff;margin:0">{rows}</body>')
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1500,'height':800});pg.goto('file:///tmp/w/sheet.html');pg.wait_for_timeout(300);pg.screenshot(path=path,full_page=True);b.close()

def pchart(h,ox,oy,sx,sy,clip=None,xg=1,yg=1,xl=(),yl=(),lines=(),segs=(),pts=(),curves=(),polys=(),texts=(),ptexts=(),axes_=True,boxed=False,
           gc='#8a8f95',gw=.8,lw=2,psegs=(),ptr=3,ax_x=None,ax_y=None,arrows=True,xfmt=None,yfmt=None,lbl=11,ylpos=None,xlpos=None,tick=3,extra=''):
    """Chart in the scan's own pixel space. origin (ox,oy) px, sx/sy px per unit (y grows upward in data space)."""
    W,H=img(h).size
    x0,y0,x1,y1=clip or (0,0,W,H)
    X=lambda v:ox+v*sx;Y=lambda v:oy-v*sy
    b=''
    import math
    if xg:
        k=math.ceil((x0-ox)/(sx*xg));
        while ox+k*sx*xg<=x1+.5:
            b+=line(ox+k*sx*xg,y0,ox+k*sx*xg,y1,gw,gc);k+=1
    if yg:
        k=math.ceil((oy-y1)/(sy*yg))
        while oy-k*sy*yg>=y0-.5:
            b+=line(x0,oy-k*sy*yg,x1,oy-k*sy*yg,gw,gc);k+=1
    inner=''
    for (a,c,d,e) in lines:
        t=1000;dx,dy=d-a,e-c;n=(dx*dx+dy*dy)**.5
        inner+=line(X(a-dx/n*t),Y(c-dy/n*t),X(d+dx/n*t),Y(e+dy/n*t),lw)
    for (a,c,d,e) in segs:inner+=line(X(a),Y(c),X(d),Y(e),lw,extra='stroke-linecap="round"')
    for (a,c,d,e) in psegs:inner+=line(a,c,d,e,lw,extra='stroke-linecap="round"')
    for P,kw in polys:inner+=poly([(X(a),Y(c)) for a,c in P],**({'w':lw}|kw))
    for f,lo,hi,n in curves:inner+=poly([(X(lo+(hi-lo)*i/n),Y(f(lo+(hi-lo)*i/n))) for i in range(n+1)],lw)
    for (x,y) in pts:inner+=dot(X(x),Y(y),ptr)
    b+=clipped(inner,x0,y0,x1,y1,'c'+h[:6])
    if boxed:b+=f'<rect x="{x0+.7}" y="{y0+.7}" width="{x1-x0-1.4}" height="{y1-y0-1.4}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    if axes_:
        ax=ax_x if ax_x is not None else oy;ay=ax_y if ax_y is not None else ox
        b+=line(x0,ax,x1-(6 if arrows else 0),ax,1.8)+line(ay,y0+(6 if arrows else 0),ay,y1,1.8)
        if arrows:b+=f'<path d="M{x1:.1f} {ax:.1f}l-8 -3.5v7z M{ay:.1f} {y0:.1f}l-3.5 8h7z" fill="{INK}"/>'
    xf=xfmt or fmt;yf=yfmt or fmt
    ax=ax_x if ax_x is not None else oy;ay=ax_y if ax_y is not None else ox
    for v in xl:b+=line(X(v),ax-tick,X(v),ax+tick,1.3)+text(X(v),ax+(xlpos if xlpos else 21),v if isinstance(v,str) else xf(v),lbl)
    for v in yl:b+=line(ay-tick,Y(v),ay+tick,Y(v),1.3)+text(ay-(ylpos if ylpos else 9),Y(v)+4,yf(v),lbl,'end')
    for (x,y,t,*r) in texts:b+=text(X(x),Y(y),t,*r)
    for (x,y,t,*r) in ptexts:b+=text(x,y,t,*r)
    return svg(h,b+extra,W,H)

def gfig(h,L=(),T=(),C=(),D=(),R=(),lw=2.3,note=None,extra=''):
    """Geometry in the scan's pixel space. T: (x,y,text[,size]) ; single capital letters are italic."""
    W,H=img(h).size;b=''
    for (x1,y1,x2,y2) in L:b+=line(x1,y1,x2,y2,lw,extra='stroke-linecap="round"')
    for (cx,cy,rx,ry) in C:b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="{lw}"/>'
    for (x,y) in D:b+=dot(x,y,3.6)
    for (x,y,ux,uy,vx,vy,s) in R:
        b+=f'<polyline points="{x+ux*s:.1f},{y+uy*s:.1f} {x+(ux+vx)*s:.1f},{y+(uy+vy)*s:.1f} {x+vx*s:.1f},{y+vy*s:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    for t in T:
        x,y,s=t[0],t[1],t[2];sz=t[3] if len(t)>3 else 15
        it=(len(s)==1 and s.isalpha()) or (len(s)==2 and s[0].isalpha() and s[1]=='°')
        b+=text(x,y+sz*.35,s,sz,style='font-style:italic' if it else '')
    if note:b+=text(W/2,H-6,note,12.5)
    return svg(h,b+extra,W,H)
