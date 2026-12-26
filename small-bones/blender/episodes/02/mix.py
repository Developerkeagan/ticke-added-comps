"""Episode 2 soundtrack: real music and real recordings, placed on the cuts.  python3 mix.py   (needs build/voice.wav and cuts.json)"""
import os,sys,json
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+"/../../../video/tools")
from score import *
p=Score(D);C=json.load(open(D+"/cuts.json"));at=lambda s,x=0:C[s][0]+x;end=lambda s:C[s][0]+C[s][1];L=p.L;x=p.sfx;bed=p.bed;W=p.W
# ---- music: one mood per chapter
p.track("Hidden_Truth",0,at("a04",.6),off=20,g=-10,fi=.4,fo=1.6)
p.track("Epic_Blockbuster_2",at("a04",.2),at("a08",.2),off=0,g=-7,fi=.8,fo=1.4)
p.track("Magic_in_the_Garden",at("a08",-.3),at("a11",.3),g=-11,fi=1.0,fo=1.0)
p.track("Lovely_Piano_Song",at("a11",-.2),at("b01",.6),off=12,g=-10,fi=1.2,fo=2.0)
p.track("The_Abyss",at("b01",-.5),at("b04",.5),off=30,g=-8,fi=1.4,fo=1.4)
p.track("Inventing_Flight",at("b04",-.3),at("b12",.2),off=6,g=-10,fi=1.0,fo=.8)
p.track("Horizon_Flare",at("b13",-.2),at("c06",.2),off=8,g=-10,fi=1.0,fo=1.4)
p.track("The_Enemy",at("c06",-.2),at("c13",.1),off=20,g=-7,fi=.6,fo=.5)
p.track("Hidden_Truth",at("c14",-.6),at("c17",.6),off=60,g=-9,fi=1.2,fo=1.2)
p.track("The_Enemy",at("c17",-.2),at("d01",.1),off=48,g=-9,fi=1.2,fo=.4)
p.track("Epic_Blockbuster_2",at("d01",-.1),at("d06",.3),off=52,g=-5,fi=.3,fo=.9)
p.track("Emotional_Blockbuster_2",at("d06",-.2),at("d10",.3),off=20,g=-7,fi=.8,fo=1.0)
p.track("The_Enemy",at("d10",-.2),at("d13",.1),off=62,g=-7,fi=.5,fo=.5)
p.track("The_Abyss",at("d13",-.3),at("d16",.4),off=90,g=-10,fi=.6,fo=.5)
p.track("Emotional_Blockbuster_2",at("d16",.6),at("d22",.2),off=44,g=-4,fi=.8,fo=.9)
p.track("Epic_Blockbuster_2",at("d22",-.2),at("d28",.2),off=60,g=-4,fi=.4,fo=1.0)
p.track("Parhelion",at("d28",-.2),at("d31",0),off=10,g=-7,fi=1.0,fo=1.2)
p.track("Nostalgic_Piano",at("d32",-.2),at("d34",.6),off=4,g=-11,fi=1.0,fo=1.4)
p.track("The_Abyss",at("d34",.2),p.end,off=120,g=-7,fi=1.4,fo=1.6)
# ---- the lie: the hall
x("gong_pp",.05,-13,dur=5,fo=3);bed("murmur_l",0,at("a03"),g=-26,wet=.3);bed("murmur_l",at("a03"),at("a04",.8),g=-17,wet=.3,start=9);x("purr",at("a03",.3),-17,dur=2,rate=.55);x("purr",at("a03",2.2),-19,dur=1.8,rate=.8,pan=.5);x("gull",at("a03",1.2),-28,dur=1.4,rate=.55,lo=1600)
x("gate_heavy",at("a04",-.1),-5,dur=3,fo=.8,wet=.3);x("orchboom",at("a04"),-8,wet=.4)
a,b=at("a04",.6),at("a08");n=int((b-a)/.55);[x("thud",a+.55*i,-8,lo=650,wet=.35) for i in range(n)];[x("steel",a+.55*i+.05,-27,start=.4*(i%6),dur=.3,hi=800) for i in range(n)];[x("stones",a+4*i,-20,start=2*i,dur=3.9,lo=1800) for i in range(3)];x("thud",at("a07",.9),-6,lo=900,wet=.2)
bed("wind_soft",at("a08"),at("a11"),g=-36);bed("murmur_l",at("a11"),at("a12",.6),g=-24,start=4,wet=.3);x("ventdown",at("a12"),-18,dur=2.4,fo=1);x("paper2",at("a13",.3),-20,dur=1.2);x("paper1",at("a14",.2),-20,dur=1.2);x("pencil3",at("a14",1.2),-27,dur=1.6)
x("thud",at("a15",.05),-10,lo=600,wet=.5);x("kitten",at("a18",.1),-27,dur=.8);x("murmur_l",at("a18"),-19,start=9,dur=2.6,fi=.3,fo=.7,wet=.3)
# ---- how we got there
bed("jet7",at("b01"),at("b02"),g=-25,lo=300);[x("thunder_far",at("b01",.4+1.6*i),-20,start=1.5*i,dur=2.6,fo=1.4) for i in range(3)];bed("shipcreak",at("b02"),at("b04"),g=-18);x("expl_far",at("b02",1.8),-13,wet=.4);bed("fire",at("b02"),at("b04"),g=-23);x("purr",at("b03",1.6),-10,dur=3.8,rate=.45,lo=900,fo=1.4,wet=.4);[x("elec1",at("b03",q),-22,dur=.5) for q in(.6,2.5,4.3)]
bed("wind_soft",at("b04"),at("b06"),g=-30);bed("typing",at("b04"),at("b06"),g=-27);bed("murmur_s",at("b04"),at("b06"),g=-29);x("beeps",at("b04",.3),-27,dur=1.8)
bed("nightamb",at("b06"),at("b13"),g=-31);bed("crickets",at("b06"),at("b13"),g=-34);x("typing",at("b06",.4),-24,dur=3.4);x("jar",at("b06",1.2),-28,dur=.8);x("switch",at("b07",.2),-24);[x("hammer2",at("b08",.5+.7*i),-24) for i in range(3)];x("impactwrench",at("b08",2.3),-27)
x("elec2",at("b09",.6),-25,dur=3.6,fo=1);x("gas",at("b10",1.2),-17,dur=3,fo=.8);x("fire",at("b10",1.0),-16,dur=3.2,fo=.6);x("rumble_up",at("b10",.4),-15);x("pencil3",at("b11",.2),-13,dur=3.8);x("paper1",at("b12",.2),-18,dur=1.0);x("typing",at("b12",.6),-22,dur=1.0)
bed("jet8",at("b13"),at("c01"),g=-19,rate=.8,lo=1500);[x("thud",at("b13",.1+.115*i),-19+5*min(1,i/30),lo=420) for i in range(39)];x("sandsteps",at("b13",1),-23,dur=3);x("barkstreet",at("b13",.4),-29,dur=2)
# ---- the hill
bed("wind_howl",at("c01"),at("d01"),g=-29,start=3);bed("fire",at("c01"),at("c06"),g=-31);[x("thunder_far",at("c01",1+4.5*i),-26,start=2*i,dur=3,fo=1.6) for i in range(4)];x("steel",at("c04",.8),-24,dur=1.6);x("gas",at("c03",1.2),-31,dur=1.0,hi=1500);x("gas",at("c05",.3),-29,dur=1.0,hi=1500)
x("elec1",at("c06",.1),-24,dur=.6,hi=900);x("orchboom",at("c07"),-7,wet=.5);bed("jet7",at("c07"),at("c10"),g=-17,start=5,lo=420);bed("shipcreak",at("c07"),at("c10"),g=-17,rate=.7);bed("fire",at("c08"),at("c09"),g=-15);x("rumble_up",at("c08",-.4),-10);x("purr",at("c09",.6),-12,dur=3,rate=.4,lo=700,wet=.5);x("timp_e3",at("c10",.1),-11,dur=3,fo=2)
for q in("c11","c12"):x("cheer1",at(q),-16,start=3*(q>"c11"),dur=C[q][1]+.2,fi=.25,fo=.4);x("clap",at(q),-22,dur=C[q][1],fi=.3,fo=.4)
[x("expl_far",at("c11",.3+.8*i),-25,hi=250) for i in range(9)];x("ventdown",at("c13",-.2),-17,dur=2.4,fo=1);x("sandsteps",at("c14",.2),-25,dur=1.2);x("elec2",at("c15",.4),-23,dur=3);x("howitzer",at("c15",1.4),-13,wet=.5);x("rumble_up",at("c16",.4),-14);x("gate_metal",at("c16",.3),-22,dur=2.4);x("chain",at("c17",.4),-21);x("steps_gravel",at("c21",1.6),-18,dur=1.6);[x("timp_e3",at("c18",.4+1.1*i),-15,dur=1,fo=.7) for i in range(8)]
# ---- the run
bed("wind_howl",at("d01"),at("d05"),g=-24,start=6);[x("stones",at("d01"),-12,start=1,dur=2.9,rate=1.35),x("gasp",at("d01",1.6),-24,dur=1)]
for q,g in(("d02",-13),("d03",-13),("d04",-17)):[x("steel",at(q,.10+.31*i),g,start=.45*(i%7),dur=.32,rate=.9+.06*(i%3)) for i in range(int(C[q][1]/.31))];[x("thud",at(q,.10+.31*i),g-3,lo=700) for i in range(int(C[q][1]/.31))]
bed("gas",at("d04"),at("d05"),g=-23,hi=900);x("gasp",at("d02",1.2),-22,dur=1);x("orchboom",at("d05"),-7,wet=.4);bed("jet7",at("d05"),at("d06"),g=-14,start=9,lo=500);bed("fire",at("d05"),at("d06"),g=-15)
x("cheer1",at("d06"),-20,start=5,dur=1.1,fo=.8);x("murmur_s",at("d06",.8),-23,dur=3.3);x("gasp",at("d06",1.4),-17,dur=1.4);x("cym_swell",at("d06",2.4),-17,dur=3)
bed("jet7",at("d07"),at("d10"),g=-16,start=3,lo=600);bed("shipcreak",at("d07"),at("d10"),g=-13);bed("fire",at("d07"),at("d10"),g=-19);[x("elec1",at("d07",.3+1.7*i),-19,dur=.6,pan=(-1)**i*.4) for i in range(7)];[x("timp_e3",at("d07",.9*i),-12,dur=.8,fo=.5) for i in range(13)];x("purr",at("d07",.8),-9,dur=3,rate=.45,lo=900,wet=.4);x("purr",at("d09",.5),-7,dur=3.4,rate=.5,lo=1000,wet=.4)
bed("jet7",at("d10"),at("d13"),g=-20,start=8,lo=420);x("rumble_up",at("d10",-.6),-9);[x("impact",at("d11",.05+.80*i+.40),-8,dur=1.2,fo=.8) for i in range(5)];[x("thud",at("d11",.40+.80*i),-9,lo=900,wet=.3) for i in range(4)];x("gate_heavy",at("d12",.1),-8,dur=1.9,fo=.6);x("gas",at("d12",.2),-16,dur=1.7,fo=.8)
bed("elec2",at("d13"),at("d16"),g=-23,hi=150);[x("timp_e3",at("d13",.4+1.0*i),-16,dur=.9,fo=.6) for i in range(10)];x("gasp",at("d14",.6),-25,dur=1.2);x("grind",at("d15",.5),-14,dur=1.8,fi=.3,fo=.2);x("switch",at("d15",2.25),-7,wet=.4);x("ventdown",at("d15",2.35),-12,dur=1.8,fo=.8)
# ---- the breath
x("rumble_up",at("d16",.4),-3,wet=.4);x("cym_swell",at("d16",.6),-10,dur=4);bed("wind_howl",at("d16",.8),at("d22"),g=-13,start=2,fi=2);bed("elec2",at("d16",1.5),at("d22"),g=-19,hi=120,fi=1.5);x("orchboom",at("d17"),-4,wet=.5);bed("jet8",at("d17"),at("d18"),g=-14,rate=.7);x("stones",at("d18",.2),-10,dur=2.8,rate=1.3);bed("sandsteps",at("d18"),at("d20"),g=-15);x("gasp",at("d19",.2),-20,dur=1.2)
bed("jet7",at("d20"),at("d21"),g=-15,start=3,lo=500);x("impact",at("d20",2.0),-1,wet=.5);x("expl_big",at("d20",2.05),-3,dur=4,fo=2.5,wet=.4);x("shipcreak",at("d20",2.2),-5,dur=3.8,rate=.55,fo=1,wet=.3);x("orchcrash",at("d20",2.0),-7,wet=.4);x("purr",at("d21",.2),-8,dur=2.4,rate=.38,lo=700,wet=.4);x("shipcreak",at("d21",.2),-11,start=4,dur=2.4,rate=.6)
# ---- over the city, and down
x("jet7",at("d22",-.6),-5,start=6,dur=4.6,fi=1.6,fo=.5,rate=.8);x("jet5",at("d22",1.2),-8,start=2,dur=3,rate=.7);x("jar",at("d22",2.2),-9,dur=.9,rate=1.3);[x("jar",at("d22",2.25+.09*i),-13,dur=.6,rate=.9+.12*i,pan=(-1)**i*.6) for i in range(9)];x("gasp",at("d22",.8),-18,dur=1.4)
bed("jet8",at("d23"),at("d25"),g=-9,start=3,rate=.65);bed("fire",at("d23"),at("d25"),g=-14);bed("shipcreak",at("d23"),at("d25"),g=-13,rate=.6);[x("expl_far",at("d24",.5+.8*i),-13,pan=(-1)**i*.5) for i in range(5)]
bed("jet7",at("d25"),at("d27"),g=-12,start=9,lo=700);x("gate_heavy",at("d26",.1),-9,dur=2.2,rate=.7);x("expl_big",at("d26",2.2),1,dur=6,fo=3,wet=.4);x("orchcrash",at("d26",2.2),-5,wet=.4);x("impact",at("d26",2.2),-2,wet=.4);bed("grind",at("d26",2.3),at("d28",.6),g=-9,rate=.5);bed("stones",at("d26",2.4),at("d28",.6),g=-10,rate=.6);x("shipcreak",at("d27",.2),-7,dur=2.8,rate=.45)
bed("grind",at("d28"),at("d29"),g=-20,rate=.45,lo=700,fo=1.5);x("thunder_big",at("d28",.2),-12,dur=3.2,fo=1.2,lo=600);bed("wind_deep",at("d28"),at("d31",1),g=-24)
[(x("thud",at("d29",q),0,lo=700,wet=.4),x("expl_far",at("d29",q),-8,wet=.4),x("stones",at("d29",q+.1),-12,dur=1.3)) for q in(.5,1.9)];x("jar",at("d29",.6),-20,dur=.6);x("thunder_far",at("d30",.2),-15,dur=5,fo=3,lo=500);x("cym_swell",at("d30",.4),-15,dur=4)
bed("wind_soft",at("d31"),at("d35"),g=-27,fi=1);x("gull",at("d31",1.6),-37,dur=1.4);x("sandsteps",at("d32",.6),-26,dur=1.4);x("jar",at("d32",2.1),-25,dur=.5);x("steps_gravel2",at("d33",3.2),-28,dur=.8)
bed("wind_deep",at("d34"),at("d35"),g=-25);x("shipcreak",at("d34",.8),-20,dur=1.8,rate=.6);bed("wind_deep",at("d35"),p.end,g=-30,lo=300,fo=2);x("shipcreak",at("d35",.2),-20,start=5,dur=2,rate=.5);x("purr",at("d35",1.1),-8,dur=3.4,rate=.4,lo=900,fi=.8,fo=1.4,wet=.4);[x("timp_e3",at("d35",.6+1.3*i),-13,dur=1.1,fo=.8) for i in range(3)];x("orchboom",at("d35",2.9),-6,wet=.6)
p.music*=1.22;p.fx*=1.45
p.mix(cut=p.end-1.3)
