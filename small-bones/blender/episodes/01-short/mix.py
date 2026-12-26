"""Soundtrack of the Short: python3 mix.py"""
import os,sys,json
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+"/../../../video/tools")
from score import *
p=Score(D);C=json.load(open(D+"/cuts.json"));at=lambda s,x=0:C[s][0]+x;x=p.sfx;bed=p.bed
p.track("The_Enemy",0,at("v06",.1),off=48,g=-6,fi=.15,fo=.5)
p.track("Epic_Blockbuster_2",at("v06",.9),at("v16",.3),off=52,g=-5,fi=.4,fo=.8)
p.track("Magic_in_the_Garden",at("v16",.6),at("v19",.1),off=52,g=-9,fi=.4,fo=.5)
p.track("The_Abyss",at("v19",-.3),p.end,off=120,g=-6,fi=.8,fo=1.6)
def cannon(t,g=-3,pan=0):x("howitzer",t,g,wet=.5,pan=pan);x("expl_space",t+.02,g-3,dur=3.2,fo=2,pan=pan);x("elec1",t,g-12,dur=.7,hi=900,pan=pan)
def laser(t,g=-12,pan=0):x("elec1",t,g,dur=.6,rate=1.7,hi=500,fo=.4,pan=pan);x("whoosh2",t,g-6,rate=1.8,pan=pan)
x("orchboom",0,-6,wet=.5);x("purr",.05,-9,dur=2.6,rate=.55,lo=900,fo=.6,wet=.3)
x("orchboom",at("v02"),-6,wet=.5);bed("jet7",at("v02"),at("v04"),g=-15,start=9,lo=320);x("shipcreak",at("v03"),-13,dur=2.2,rate=.7,fo=.6);x("purr",at("v04"),-7,dur=1.4,rate=.42,lo=900,wet=.5);x("impact",at("v05",.05),-6,wet=.4)
x("rumble_up",at("v06",-.8),-6,wet=.3);x("crane_roll",at("v06",.1),-7,dur=1.4,rate=.7,fo=.3)
[cannon(at("v07",.12+.24*i),-4-abs(i-3)*.6,-.6+.2*i) for i in range(7)]
bed("gunbattle",at("v08"),at("v10"),g=-19,lo=3500);[x("thunder_far",at("v08",.1+.8*i),-9,start=1.5*i,dur=2.2,fo=1.2) for i in range(3)];[cannon(at("v08",o),-9,q) for o,q in((.2,-.4),(1.0,.4))];laser(at("v09",.33),-4);x("howitzer",at("v09",.9),-3,wet=.5);x("expl_big",at("v09",1.1),-1,dur=2.6,fo=1.6,wet=.4)
[x("weld",at("v10",.1+.8*i),-16,start=.5*i,dur=.8) for i in range(2)];x("jet6",at("v11"),-12,start=4,dur=1.7,fo=.4);[cannon(at("v11",o),-8,q) for o,q in((.5,-.3),(1.0,.4))];x("expl_big",at("v11",1.0),-6,dur=2,fo=1.2)
x("gong_pp",at("v12"),-11,dur=4,fo=2);bed("murmur_l",at("v12"),at("v13"),g=-20,wet=.3);x("orchboom",at("v13"),-4,wet=.5);[x("thud",at("v13",.52*i),-7,lo=650,wet=.35) for i in range(6)]
x("steps_gravel2",at("v15",.4),-27,dur=1.4,lo=3000);x("thud",at("v16",.62),-2,wet=.4)
x("cheer1",at("v17",-.1),-13,start=2.4,dur=3.0,fi=.2,fo=.5,rate=.92);x("cheer2",at("v17"),-18,dur=2.8,fi=.3,fo=.5,rate=.8);bed("wind_deep",at("v19"),at("v20"),g=-30,lo=300);x("timp_e3",at("v19",.2),-12,dur=4,fo=2)
bed("jet7",at("v20"),p.end-1,g=-22,start=4,lo=400,fo=1);x("expl_space",at("v21"),-10,dur=3.4,fo=2,lo=900)
p.music*=1.22;p.fx*=1.45
p.mix(cut=p.end-1.1)
