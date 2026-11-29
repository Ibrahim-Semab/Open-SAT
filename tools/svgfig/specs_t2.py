from lib import *
com=lambda v:f'{int(v):,}'
def rng(a,b,s):
    out=[];v=a
    while v<=b+1e-9:out.append(round(v,6));v+=s
    return out
@fig('c2e13d09d42a')
def _():return chart('c2e13d09d42a',(0,20),(0,20),1,1,xl=rng(0,20,2),yl=rng(0,20,2),title='Number of Cornflowers and Wallflowers\nat Garden Store',xlabel='Number of cornflowers',ylabel='Number of wallflowers',pts=[(0,12),(4,9),(8,6),(12,3),(16,0)])
@fig('558190e973c5')
def _():return chart('558190e973c5',(6000,9000),(37,45),500,1,xl=rng(6000,9000,500),yl=rng(37,45,1),title='Temperature and Elevation',xlabel='Elevation (feet)',ylabel='Temperature (°F)',xfmt=com,
  pts=[(6400,42.9),(6750,43.8),(6750,42),(7500,42.3),(8000,40.5),(8000,40),(8800,38.5),(8800,37.5)],poly_=[([(6000,44.1),(9000,38.2)],{})])
@fig('4e181c6f2457')
def _():return chart('4e181c6f2457',(0,30),(0,8),5,1,xl=rng(0,30,5),yl=rng(0,8,1),title="Theresa’s Running Speed and Time",xlabel='Time (minutes)',ylabel='Speed (miles per hour)',
  poly_=[([(0,0),(5,7),(10,7),(20,5),(25,8),(30,0)],{})],pts=[(0,0),(5,7),(10,7),(20,5),(25,8),(30,0)])
@fig('ac2fe806d85e')
def _():return chart('ac2fe806d85e',(0,5.8),(0,6.4),1,1,xl=rng(0,5,1),yl=rng(0,6,1),style='cross',ml=24,mb=22,
  pts=[(0,6),(.5,5.25),(1,5),(1.5,4.25),(2,4),(2.5,3.5),(3,3),(3.5,2.25),(4,2),(4.5,1.25),(5,1)])
@fig('74b82006a7ba')
def _():return chart('74b82006a7ba',(25,36),(0,680),1,40,xl=(25,27,29,31,33,35),yl=rng(0,640,80),title='Number of Beach Visitors\nversus Temperature',xlabel='Average temperature (°C)',ylabel='Number of people',
  pts=[(27,120),(28,360),(29,240),(30,375),(30,320),(31,480),(31.5,560),(33,480),(34,640),(34,540),(35,620)],poly_=[([(25,80),(35.6,660)],{})])
@fig('61190bef58aa')
def _():return chart('61190bef58aa',(0,3.2),(3,6),.4,.5,xl=rng(0,3.2,.4),yl=rng(3,6,.5),title='Distance and Density of Planetoids\nin the Inner Solar System',xlabel='Distance from the Sun (AU)',ylabel='Density (g/cm³)',
  pts=[(.35,5.4),(.7,5.2),(1,5.5),(1.5,3.9),(2.3,3.5),(2.65,3.2),(2.8,3.4)],poly_=[([(0,5.8),(2.95,3)],{})])
@fig('966ff722578a')
def _():return chart('966ff722578a',(0,6.4),(6,12.4),1,1,xl=rng(0,6,1),yl=rng(6,12,1),style='cross',ml=30,mb=26,
  pts=[(0,12),(.75,11),(1,12),(1.5,10.25),(2,10),(2.25,9.25),(3,9),(3.5,8),(3.75,8.25),(4,7)],poly_=[([(0,12.2),(5.3,6)],{})])
@fig('0c3d2571070a')
def _():return chart('0c3d2571070a',(0,6),(0,20),1,2,xl=rng(0,6,1),yl=rng(0,20,2),xlabel='High jump height (feet)',ylabel='Long jump distance (feet)',
  pts=[(1,2),(1,6),(1.5,4),(1.5,5),(1.5,8),(2,7),(2.5,8),(2.5,9),(2.5,11),(3,9),(3,10),(3,12),(3.5,10),(3.5,11),(3.5,13),(3.5,17),(4,13),(4,16),(4.5,17),(5,15)])
@fig('d059ece770c5')
def _():return chart('d059ece770c5',(0,140),(0,220),10,20,xl=rng(0,140,20),yl=rng(0,220,20),title='Temperature of a Cup of Coffee\nduring an Experiment',xlabel='Time since cup was removed\nfrom heat source (minutes)',ylabel='Temperature (°F)',
  pts=[(0,195),(10,153),(20,136),(30,123),(40,109),(50,99),(60,91),(70,86),(80,83),(90,80),(100,77),(110,75),(120,73),(130,72),(140,72)])
@fig('c4cfeb5e26f5')
def _():return chart('c4cfeb5e26f5',(10,26),(300,1000),2,100,xl=rng(10,26,2),yl=rng(300,1000,100),title='Ice Cream Sales',xlabel='Temperature (°C)',ylabel='Sales (dollars)',yfmt=com,ml=64,
  pts=[(12,490),(14.2,520),(15.2,635),(16.4,625),(17.2,710),(18.1,725),(18.4,710),(19.4,715),(22,825),(22.6,745),(23.3,845),(25.1,910)],poly_=[([(10.9,440),(25.8,935)],{})])

import numpy as np
@fig('ea75e72843e1')
def _():return chart('ea75e72843e1',(0,3.4),(0,420),.5,50,xl=(0,1,2,3),yl=rng(0,400,50),style='cross',title='Size and Sale Price\nof Houses in Town H',xlabel='Size (thousands of square feet)',ylabel='Sale price (thousands of dollars)',ml=52,
  pts=[(.9,183),(1,198),(1.15,198),(1.2,235),(1.3,222),(1.4,185),(1.4,287),(1.5,317),(1.55,338),(1.6,248),(1.55,215),(1.75,238),(1.8,243),(1.8,272),(1.95,327),(2,225),(2.05,272),(2.1,357),(2.1,240),(2.25,340),(2.25,278),(2.5,357),(2.55,350),(2.7,327),(2.8,350)])
@fig('df7c38b6d70f')
def _():return chart('df7c38b6d70f',(0,88),(0,380),20,50,xl=rng(0,80,20),yl=rng(0,350,50),style='cross',title='Vehicle Stopping Distance',xlabel='Speed (miles per hour)',ylabel='Stopping distance (feet)',ml=52,
  pts=[(20,40),(30,75),(40,122),(50,185),(60,238),(70,315)],curves=[(lambda x:0.05*x*x+x,20,70,40)])
@fig('3b3737e5e2b2')
def _():return chart('3b3737e5e2b2',(0,15),(0,80000),5,20000,xl=rng(0,15,5),yl=rng(0,80000,20000),yfmt=com,title='Railroad Museum Visitors',xlabel='Years since 1968',ylabel='Annual visitors',ml=70,
  pts=[(0,5000),(1,21000),(2,42000),(3,26000),(4,26500),(5,46000),(6,43500),(7,46500),(8,63000),(9,65000),(10,58500),(11,58500),(12,74000)],poly_=[([(0,16000),(12,72000)],{})])
@fig('78f1557dae58')
def _():return chart('78f1557dae58',(-1.4,20.6),(-0.8,10.4),None,None,xl=(5,10,15,20),yl=(5,10),style='cross',xlabel='Number of hours at job A',ylabel='Number of hours\nat job B',ml=64,mb=46,mt=24,
  pts=[(0,8),(16,0)],poly_=[([(0,8),(16,0)],{})],texts=[(-0.8,-1.0,'O',12,'end')])
@fig('5b79d6fba036')
def _():return chart('5b79d6fba036',(250,3500),(0,14500),250,2000,xl=rng(500,3000,500),yl=rng(0,14000,2000),yfmt=com,xfmt=com,style='cross',xlabel='Elevation (meters)',ylabel='Measure of plant diversity',ml=70,
  curves=[(lambda x:13500-0.00321*(x-1250)**2,250,3300,80)])
@fig('7bdbae4751a2')
def _():return chart('7bdbae4751a2',(2000,2008),(0,300),None,50,xl=rng(2000,2008,2),yl=rng(0,300,50),xlabel='Graduating class year',ylabel='Number of graduates\nwho enrolled in college',ml=70,
  pts=[(2001,225),(2002,220),(2003,230),(2004,270),(2005,280),(2006,260),(2007,275)],poly_=[([(2001,225),(2002,220),(2003,230),(2004,270),(2005,280),(2006,260),(2007,275)],{})])
from scipy.interpolate import PchipInterpolator
_bd=PchipInterpolator([0,10,20,30,40,50,60,70,80],[0,14,45,98,150,222,305,410,625])
@fig('b6c7b3b5872a')
def _():return chart('b6c7b3b5872a',(0,80),(0,600),20,100,xl=rng(0,80,20),yl=rng(0,600,100),title='Braking Distance versus Speed',xlabel='Speed (miles per hour)',ylabel='Braking distance (feet)',ml=52,
  curves=[(lambda x:max(0,float(_bd(x))),0,80,80)])
@fig('41f88de788b1')
def _():
    Y=[40,12.5,12.5,13.5,9.5,5,7.5,56,10,2,3,32,18]
    pts=[(2003+i,v) for i,v in enumerate(Y)]
    return chart('41f88de788b1',(2003,2015),(0,60),None,10,xl=rng(2003,2015,1),yl=rng(0,60,10),xlabel='Year',ylabel='Annual snowfall (inches)',ml=50,
      pts=pts,poly_=[(pts,{})],texts=[(2003.1,44.5,'(2003, 40)',12,'start'),(2005.7,19,'(2007, 10)',12,'start')],xfmt=lambda v:str(int(v)),xrot=1,mb=54)
@fig('c7d26a025b88')
def _():return chart('c7d26a025b88',(0,50),(0,80),10,10,xl=rng(0,50,10),yl=rng(0,80,10),title='Total Protein and Total Fat\nfor Eight Sandwiches',xlabel='Total protein (grams)',ylabel='Total fat (grams)',
  pts=[(9,16),(13,21),(22,36),(26,43),(28,47),(35,56),(44,70),(49,75)],poly_=[([(9,16.5),(49,76)],{})])
