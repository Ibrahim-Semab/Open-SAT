from lib import *
ital=lambda t:f'<tspan font-style="italic">{t}</tspan>'
def mini(h,ox,oy,u,clip,psegs,xl=(),yl=(),yt=None,xt=None,uy=None):
    W,H=img(h).size
    return pchart(h,ox,oy,u,uy or u,clip=clip,psegs=psegs,xl=xl,yl=yl,lw=2.4,lbl=11,
       ptexts=[(ox+10,clip[1]-1,ital('y'),13,'start'),(clip[2]-1,oy+14,ital('x'),13,'end')])
@fig('7d9373b20a9d')
def _():return mini('7d9373b20a9d',86,128,17.6,(0,45,170,212),[(6,57,160,127)])
@fig('886ba653bff3')
def _():return mini('886ba653bff3',86,128,17.6,(0,45,170,212),[(42,50,166,172)])
@fig('f74c97c5b140')
def _():return mini('f74c97c5b140',79,123,17.7,(0,45,170,201),[(0,80,117,201)])
@fig('564200e65eb0')
def _():return mini('564200e65eb0',80,123,17.7,(0,40,170,201),[(58,44,134,201)])
@fig('e471ea80e378')
def _():return mini('e471ea80e378',91,121,18,(0,30,190,204),[(13,203,92,33),(10,86,180,120)])
@fig('185294d09743')
def _():return mini('185294d09743',90,124,18,(0,30,190,207),[(90,37,162,203),(7,122,171,88)])
@fig('e5548a0ea9a9')
def _():return mini('e5548a0ea9a9',92,121,18,(0,30,190,204),[(23,38,172,180),(86,198,165,126)])
@fig('0b26886ff51b')
def _():return mini('0b26886ff51b',91,123,18,(0,30,190,210),[(14,206,91,48),(7,161,190,123)])

@fig('5f81e73299ef')
def _():return pchart('5f81e73299ef',161,116,29.2,30,clip=(0,45,351,216),xg=1,yg=1,psegs=[(0,102,324,185)],ptexts=[(150,88,'1',11,'end'),(190,134,'1',11),(336,112,ital('x'),13),(170,56,ital('y'),13,'start')],lw=2.4)
@fig('d89f7320264b')
def _():return pchart('d89f7320264b',65,269,31.8,30.9,clip=(8,40,318,282),xg=1,yg=1,xl=(0,1,2,3,4,5,6,7),yl=(1,2,3,4,5,6,7),xlpos=22,ylpos=14,
  segs=[(0,0,3.7,7.4)],ptexts=[(67,18,ital('d'),13),(327,273,ital('m'),13),(182,325,'Time (minutes)',14),(20,165,'Distance traveled (feet)',14,'middle','',-90)],lw=2.4)
def cub(h,f,tx):
    return pchart(h,122.5,162,24.6,23.8,clip=(0,30,273,284),xg=1,yg=1,curves=[(f,-1.9,1.9,60)],xl=(-4,4),yl=(-4,4),ptexts=[(112,174,'O',11,'end'),(268,168,ital('x'),13),(132,40,ital('y'),13,'start')]+tx,lw=2.2)
@fig('4174b8e9ede3')
def _():return cub('4174b8e9ede3',lambda x:-x**3,[])
@fig('ba37a83b7384')
def _():return cub('ba37a83b7384',lambda x:x**3,[])
@fig('d60d101e1e1f')
def _():return pchart('d60d101e1e1f',178.5,208.5,36.6,1.465,clip=(0,50,383,262),xg=1,yg=25,xl=(-4,-3,-2,-1,1,2,3,4),yl=(-25,25,50,75,100),
  curves=[(lambda x:5*1.9**(-x),-4.56,4.6,80)],
  ptexts=[(170,222,'O',11,'end'),(370,212,ital('x'),13),(188,45,ital('y'),13,'start')])
@fig('f7b2da966c27')
def _():return pchart('f7b2da966c27',180,206,36.8,1.465,clip=(0,50,383,262),xg=1,yg=25,xl=(-4,-3,-2,-1,1,2,3,4),yl=(-25,25,50,75,100),
  curves=[(lambda x:5*1.9**x,-4.9,4.55,80)],
  ptexts=[(172,222,'O',11,'end'),(372,210,ital('x'),13),(190,45,ital('y'),13,'start')])
@fig('56e04844cf20')
def _():return pchart('56e04844cf20',120.8,159.5,12,12,clip=(0,30,268,278),xg=2,yg=2,xl=(-8,-4,4,8),yl=(-8,-4,4,8),curves=[(lambda x:x*x+4,-2.4,2.4,50)],
  ptexts=[(110,173,'O',11,'end'),(262,165,ital('x'),13),(130,40,ital('y'),13,'start')],lw=2.2)

@fig('98ce965f012c')
def _():return cub('98ce965f012c',lambda x:x**3+1,[]).replace('','') if False else pchart('98ce965f012c',122.5,162,24.6,23.8,clip=(0,30,273,284),xg=1,yg=1,curves=[(lambda x:x**3+1,-1.8,1.55,60)],xl=(-4,4),yl=(-4,4),ptexts=[(112,174,'O',11,'end'),(268,168,ital('x'),13),(132,40,ital('y'),13,'start')],lw=2.2)
@fig('c9b4f15485ef')
def _():return pchart('c9b4f15485ef',123.5,162,24.6,23.8,clip=(0,30,273,284),xg=1,yg=1,curves=[(lambda x:3.2*x**3,-1.18,1.13,60)],xl=(-4,4),yl=(-4,4),ptexts=[(113,174,'O',11,'end'),(268,168,ital('x'),13),(133,40,ital('y'),13,'start')],lw=2.2)
@fig('3bdfe3b2f074')
def _():return pchart('3bdfe3b2f074',178,207.5,36.9,1.45,clip=(0,50,383,262),xg=1,yg=25,xl=(-4,-3,-2,-1,1,2,3,4),yl=(-25,25,50,75,100),
  curves=[(lambda x:2*3.8**x,-4.8,2.98,90)],ptexts=[(170,222,'O',11,'end'),(372,211,ital('x'),13),(188,45,ital('y'),13,'start')])
@fig('f8a08a61ac8b')
def _():return pchart('f8a08a61ac8b',180,208.5,36.8,1.45,clip=(0,50,383,262),xg=1,yg=25,xl=(-4,-3,-2,-1,1,2,3,4),yl=(-25,25,50,75,100),
  curves=[(lambda x:2*4.1**(-x),-2.85,4.8,90)],ptexts=[(172,222,'O',11,'end'),(372,211,ital('x'),13),(190,45,ital('y'),13,'start')])
def par(h,ox,f,lo,hi):
    return pchart(h,ox,160,11.75,11.6,clip=(0,30,268,278),xg=2,yg=2,xl=(-8,-4,4,8),yl=(-8,-4,4,8),curves=[(f,lo,hi,60)],
      ptexts=[(ox-10,173,'O',11,'end'),(262,166,ital('x'),13),(ox+9,40,ital('y'),13,'start')],lw=2.2)
@fig('2390937d6f71')
def _():return par('2390937d6f71',123,lambda x:(x+4)**2,-7.1,-0.9)
@fig('af7625705d9e')
def _():return par('af7625705d9e',123,lambda x:(x-4)**2,0.9,7.1)
