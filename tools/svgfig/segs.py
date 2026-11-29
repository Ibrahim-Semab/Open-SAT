import cv2,numpy as np,math
from lib import img
def detect(h,minlen=25,thr=0.5):
    g=np.asarray(img(h));g=cv2.resize(g,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC)
    b=(g<150).astype(np.uint8)*255
    L=cv2.HoughLinesP(b,1,np.pi/360,threshold=40,minLineLength=minlen*3,maxLineGap=12)
    out=[]
    if L is None:return out
    for x1,y1,x2,y2 in np.asarray(L).reshape(-1,4):out.append((x1/3,y1/3,x2/3,y2/3))
    # merge near-duplicates
    m=[]
    for s in out:
        a=math.atan2(s[3]-s[1],s[2]-s[0])%math.pi
        for t in m:
            if abs((a-t[4]+math.pi/2)%math.pi-math.pi/2)<0.05:
                # same direction; check distance of endpoints to t's line
                (x1,y1,x2,y2,_)=t;d=abs((y2-y1)*s[0]-(x2-x1)*s[1]+x2*y1-y2*x1)/max(1e-6,math.hypot(x2-x1,y2-y1))
                d2=abs((y2-y1)*s[2]-(x2-x1)*s[3]+x2*y1-y2*x1)/max(1e-6,math.hypot(x2-x1,y2-y1))
                if d<3 and d2<3:
                    pts=[(x1,y1),(x2,y2),(s[0],s[1]),(s[2],s[3])]
                    ux,uy=math.cos(a),math.sin(a);pts.sort(key=lambda p:p[0]*ux+p[1]*uy)
                    t[0:4]=[pts[0][0],pts[0][1],pts[-1][0],pts[-1][1]];break
        else:m.append([s[0],s[1],s[2],s[3],a])
    return [tuple(round(v,1) for v in t[:4]) for t in m]
def overlay(h,path,scale=3):
    from PIL import Image,ImageDraw
    im=img(h).convert('RGB');W,H=im.size;im=im.resize((W*scale,H*scale));d=ImageDraw.Draw(im)
    S=detect(h)
    for i,(a,b,c,e) in enumerate(S):
        d.line([(a*scale,b*scale),(c*scale,e*scale)],fill=(255,0,0),width=1);d.text(((a+c)/2*scale+3,(b+e)/2*scale),str(i),fill=(0,0,255))
    im.save(path);return S
