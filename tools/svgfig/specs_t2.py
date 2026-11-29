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
def _():return chart('c4cfeb5e26f5',(10,26),(300,1000),2,100,xl=rng(10,26,2),yl=rng(300,1000,100),title='Ice Cream Sales',xlabel='Temperature (°C)',ylabel='Sales (dollars)',yfmt=com,ml=58,
  pts=[(12,490),(14.2,520),(15.2,635),(16.4,625),(17.2,710),(18.1,725),(18.4,710),(19.4,715),(22,825),(22.6,745),(23.3,845),(25.1,910)],poly_=[([(10.9,440),(25.8,935)],{})])
