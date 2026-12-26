"""Episode 1 soundtrack: real music and real recordings, placed on the cuts.  python3 mix.py   (needs build/voice.wav and cuts.json)"""
import os,sys,json
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+"/../../../video/tools")
from score import *
p=Score(D);C=json.load(open(D+"/cuts.json"));at=lambda s,x=0:C[s][0]+x;end=lambda s:C[s][0]+C[s][1];L=p.L;E=p.E;x=p.sfx;bed=p.bed;W=p.W
# ---- music: one mood per chapter
p.track("The_Abyss",0,at("b01",.5),off=30,g=-7,fi=.3,fo=2)
p.track("Hidden_Truth",at("b01",-.6),at("c01",1.2),g=-10,fi=2,fo=2.5)
p.track("Inventing_Flight",at("c01",-.4),at("c05",.3),g=-12,fi=1.2,fo=1.0)
p.track("Infinite_Wonder",at("c05",2.6),at("d06",.5),g=-9,fi=1.5,fo=2)
p.track("The_Abyss",at("d06",-.6),at("e07",.8),off=40,g=-11,fi=1.8,fo=2.5)
p.track("Hidden_Truth",at("e07",-1),at("e13",.6),off=42,g=-10,fi=2,fo=2)
p.track("Parhelion",at("e13",-.6),at("f01",-.2),g=-10,fi=1.5,fo=1.2)
p.track("The_Enemy",at("f01",-.4),at("g01",.2),g=-7,fi=.6,fo=1.8)
p.track("Horizon_Flare",at("g01",-.2),at("h01",0),off=8,g=-8,fi=1.5,fo=.8)
p.track("The_Enemy",at("h01",-.2),at("h07",-.1),off=48,g=-7,fi=.8,fo=.5)
p.track("Epic_Blockbuster_2",at("h07",1.6),at("h14",.1),off=52,g=-4,fi=.5,fo=.8)
p.track("Nostalgic_Piano",at("h15",-.8),at("h18",1.0),g=-10,fi=1.8,fo=2)
p.track("Inventing_Flight",at("i01",-.3),at("i07",.8),off=20,g=-9,fi=1.2,fo=1.2)
p.track("Emotional_Blockbuster_2",at("i07",0),at("i17",.4),off=44,g=-6,fi=1,fo=1.6)
p.track("The_Abyss",at("i17",-.6),at("j02",.2),off=90,g=-9,fi=1.2,fo=1.6)
p.track("Infinite_Wonder",at("j02",-.4),at("j07",.4),off=60,g=-8,fi=1,fo=1.5)
p.track("Magic_in_the_Garden",at("j07",-.2),at("j10",.2),g=-10,fi=1,fo=.9)
p.track("Epic_Blockbuster_2",at("j11",.6),at("j21",.2),off=0,g=-5,fi=1.0,fo=1.2)
p.track("Lovely_Piano_Song",at("j24",-.3),at("j32",.6),g=-11,fi=1.2,fo=.4)
p.track("Hidden_Truth",at("k01",-.2),at("k08",-.2),off=20,g=-8,fi=1,fo=.6)
p.track("Magic_in_the_Garden",at("k08",-.1),at("k14",.2),off=52,g=-9,fi=.4,fo=.7)
p.track("Lovely_Piano_Song",at("k15",-.2),at("k17",.2),off=40,g=-12,fi=.8,fo=1.2)
p.track("The_Abyss",at("k17",-.4),p.end,off=120,g=-7,fi=1.8,fo=2.2)
# ---- opening
bed("wind_howl",0,at("a02"),g=-30);x("gong_ff",.1,-10,dur=5,fo=3);[x("thud",t,-13,lo=500,wet=.4) for t in(.4,1.1,1.8,2.5,3.2)]
x("whoosh1",at("a02",-.5),-18,dur=1.6,fo=.6);x("timp_e3",at("a02"),-12,dur=4,fo=2);bed("wind_soft",at("a03"),at("b01"),g=-24);x("sandsteps",at("a03",.6),-28,dur=3,lo=2500);x("elec2",at("a03",2.6),-30,dur=2.4,fi=1,fo=.8,hi=400)
bed("wind_howl",at("b01"),at("b02"),g=-24);bed("wind_deep",at("b03"),at("b04"),g=-26);bed("industfan",at("b02"),at("b06"),g=-34,lo=700)
[x("expl_far",at("b04",.35+.55*i),-19,lo=900) for i in range(5)]
x("gate_heavy",at("b06",.1),-10,dur=3.2,fo=1);x("stones",at("b06",.2),-20,dur=2.6);x("steps_gravel",at("b07",.1),-20,dur=2.4);x("gate_heavy",at("b07",1.5),-10,dur=3.4,fo=1.4,rate=.9);x("stones",at("b07",1.7),-21,start=5,dur=2.6);x("thud",at("b07",3.25),-8,wet=.6,lo=700)
[x("shutter",at("b08",.4+.5*i),-20,start=1.0*i,dur=.35) for i in range(5)];bed("wind_howl",at("b07"),at("b08"),g=-28);bed("wind_howl",at("b09"),at("c01"),g=-25,start=8);x("stones",at("b11",.5),-30,start=9,dur=3,lo=1500)
# ---- the rover
bed("wind_howl",at("c01"),at("d01"),g=-27,start=3);bed("industfan",at("c01"),at("c04",.8),g=-27,rate=1.35,lo=1800);bed("grind",at("c01"),at("c04",.8),g=-32,lo=1200);bed("sandsteps",at("c02"),at("c03"),g=-22);bed("sandsteps",at("c03"),at("c04"),g=-27)
x("stones",at("c04",.6),-12,dur=2.2);x("thud",at("c04",.9),-9,lo=900);x("steel",at("c04",1.0),-22,dur=1.5);x("sandsteps",at("c04",1.4),-15,dur=2.4,fo=1.5);x("cym_swell",at("c05",-.2),-19,dur=4,fo=2);bed("industfan",at("c06"),at("d01"),g=-34,lo=600);x("timp_e3",at("c06"),-15,dur=4,fo=2)
# ---- Earth hears
bed("crickets",at("d01"),at("d02"),g=-32);x("beeps",at("d01",.5),-24,dur=2);x("autofocus",at("d02",.2),-28,dur=2);x("shutter",at("d03",.3),-22,dur=.5);x("shutter",at("d03",1.8),-22,start=2,dur=.5)
x("cheer1",at("d04",.2),-15,dur=3.6,fi=.6,fo=.5);[x("expl_far",at("d04",.4+.42*i),-24,hi=250) for i in range(8)];x("cheer2",at("d05",0),-14,dur=2.9,fo=1.0);x("clap",at("d05",.4),-20,dur=2.4,fo=.8)
bed("clock",at("d06"),at("d09"),g=-31);x("paper1",at("d07",1),-30,dur=2);bed("wind_howl",at("d10"),at("d11"),g=-23,start=10);x("timp_e3",at("d11",.2),-14,dur=4.5,fo=3)
# ---- the meeting
x("gate_metal",at("e01",.1),-17,dur=3.6,fo=1);[x("stones",at("e01",.5+.62*i),-23,start=1.2*i,dur=.4,lo=2500,wet=.35) for i in range(6)];x("lightsup",at("e02"),-20,dur=2.6);bed("industfan",at("e02"),at("e13"),g=-39,lo=500);x("murmur_s",at("e02",.3),-29,dur=4,fo=1)
x("paper2",at("e04",.3),-15,dur=1.4);x("jet6",at("e07",0),-29,dur=3.2,fi=.8,fo=.8,lo=700);x("murmur_s",at("e08",.3),-26,start=8,dur=3);x("impact",at("e11",.1),-24,dur=2.5,fo=1.5,lo=400);bed("clock",at("e12"),at("e13"),g=-27)
x("elec1",at("e13",.6),-23,dur=3,fi=.6);x("switch",at("e14",.2),-22);bed("elec2",at("e14"),at("e16"),g=-28,hi=200);x("rumble_up",at("e15",1),-14,wet=.4);x("lightsup",at("e15",.5),-18,dur=5,fo=2);x("pencil3",at("e16",4.0),-20,dur=3.6);x("timp_roll",at("e16",5.2),-19,dur=3.4,fi=2.2,fo=.5)
# ---- the Skarn
x("orchboom",at("f01"),-6,wet=.5);bed("jet7",at("f01"),at("f02"),g=-20,lo=380);bed("shipcreak",at("f02"),at("f04"),g=-23);x("beeps",at("f02",.8),-27,dur=1.6);x("purr",at("f02",.4),-13,dur=5.6,rate=.55,lo=900,fo=1,wet=.3)
[x("timp_e3",at("f04",.62*i),-13,dur=.6,fo=.4) for i in range(6)];x("stones",at("f04"),-14,dur=3.4,lo=1200);x("jet5",at("f05"),-16,dur=3.4,lo=900);[x("expl_far",at("f05",.3+.5*i),-14) for i in range(6)];x("expl_big",at("f06",.2),-9,dur=4.4,fo=1.5);x("stones",at("f06"),-15,start=6,dur=4.2,lo=1200);bed("fire",at("f06"),at("f07"),g=-22);x("purr",at("f07",.2),-9,dur=3.8,rate=.45,lo=800,fo=1.4,wet=.4);x("gasp",at("f07",2.6),-24,dur=1.2,rate=.6)
# ---- six days
bed("crickets",at("g01"),at("g04"),g=-28);bed("wind_soft",at("g01"),at("g04"),g=-30);x("autofocus",at("g01",1),-28,dur=2);x("cym_swell",at("g03",-.8),-18,dur=3);bed("jet7",at("g04"),at("g06"),g=-17,start=5,lo=420);x("orchboom",at("g05"),-9,wet=.5);x("paper2",at("g06",.1),-13,dur=1.6)
bed("factory",at("g07"),at("g10"),g=-20);[x("weld",at("g07",.2+1.7*i),-20,start=.4*i,dur=1.2) for i in range(2)];x("crane_roll",at("g08",.1),-17,dur=3.4);x("crane_bang",at("g08",2.2),-14);[x("impactwrench",at("g09",.8+1.3*i),-21) for i in range(4)];[x("hammer2",at("g09",.3+.9*i),-24) for i in range(7)]
x("impact",at("g10",.05),-7,wet=.4);bed("city",at("g10"),at("g11"),g=-26);x("timp_e3",at("g11"),-9,dur=3,fo=2);bed("wind_deep",at("g10"),at("h01"),g=-26)
x("elec1",at("g12",2.2),-16,dur=2.4);x("rumble_up",at("g12",2.0),-9,wet=.4);bed("elec2",at("g12",2.4),at("g13"),g=-24,hi=150);[x("switch",at("g13",.6+.22*i),-21,wet=.6) for i in range(12)];x("lightsup",at("g13",.4),-19,dur=4.2,fo=1.5)
# ---- the day
x("orchboom",at("h01"),-4,wet=.6);bed("jet7",at("h01"),at("h02"),g=-14,start=9,lo=320);x("purr",W("h1",-1)-.1 if L["h1"] else at("h02",1.5),-8,dur=1.6,rate=.42,lo=900,wet=.5);x("gong_ff",at("h02",1.6),-15,dur=3,fo=2)
bed("typing",at("h03"),at("h05"),g=-33);x("beeps",at("h03",.2),-25,dur=2.2);x("switch",at("h03",1.0),-16);x("gas",at("h03",1.15),-27,hi=1500)
x("shipcreak",at("h05"),-9,dur=3.4,rate=.7,fo=1);x("jet5",at("h05",.6),-12,start=3,dur=3.4,fi=.8);x("jet8",at("h06"),-9,start=2,dur=4.4);x("jet6",at("h06",1.4),-11,start=4,dur=3.2,pan=.5)
x("rumble_up",at("h07",-.4),-5,wet=.3);x("lightsup",at("h07",-.2),-14,dur=2.7);x("elec1",at("h07",.5),-15,dur=2);fire=[]
def cannon(t,g=-3,pan=0):x("howitzer",t,g,wet=.5,pan=pan);x("expl_space",t+.02,g-3,dur=3.2,fo=2,pan=pan);x("elec1",t,g-12,dur=.7,hi=900,pan=pan)
[cannon(at("h08",.12+.21*i),-4-abs(i-3)*.6,-.6+.2*i) for i in range(7)];cannon(at("h08",1.8),-6);cannon(at("h08",2.5),-6,.4)
def laser(t,g=-12,pan=0):x("elec1",t,g,dur=.6,rate=1.7,hi=500,fo=.4,pan=pan);x("whoosh2",t,g-6,rate=1.8,pan=pan)
laser(at("h08",.05),-8);laser(at("h10",.33),-4);x("timp_e3",at("h10",.33),-12,dur=2,fo=1);x("howitzer",at("h10",.92),-3,wet=.5)
for q in("f05","h06","h09","h11","h12"):[laser(at(q,.6+.42*i),-15,(-1)**i*.5) for i in range(int((C[q][1]-.6)/.42))]
x("crane_roll",at("h07",.1),-7,dur=1.5,rate=.7,fo=.3);x("gate_metal",at("h07",1.2),-12,dur=1.2,lo=1500)
for i,(s,g) in enumerate((("h09",-5),("h10",-7),("h11",-7),("h12",-4))):
    bed("gunbattle",at(s),end(s),g=-19,start=3*i,lo=3500);x("jet"+"5678"[i],at(s),-12,start=5,dur=C[s][1],fo=.3);[x(n,at(s,o),g+q,start=0,dur=2.6,fo=1.4,pan=pp) for n,o,q,pp in(("expl_big",.3,0,-.4),("expl_far",.9,-3,.5),("expl_space",1.4,0,.2),("expl_far",2.0,-3,-.5),("expl_big",2.4,-1,.4))]
    [cannon(at(s,o),-11,(-1)**i*.4) for o in(.1,1.5)]
x("expl_big",at("h10",3.0),0,dur=6,fo=3.5,wet=.4);x("orchcrash",at("h10",3.0),-8,wet=.4)
[x("thunder_far",at("h13",.2+.9*i),-12,start=1.5*i,dur=2.4,fo=1.4) for i in range(4)];bed("wind_soft",at("h13"),at("h14"),g=-26);x("gasp",at("h13",.4),-26,dur=2)
bed("wind_deep",at("h14"),at("h15"),g=-33,lo=300);x("shipcreak",at("h14",.8),-26,dur=3,rate=.6,lo=600)
bed("fire",at("h15"),at("h17"),g=-26);[x("thunder_far",at("h15",.6+2.1*i),-23,start=2*i,dur=2.6,fo=1.6) for i in range(4)];bed("nightamb",at("h15"),at("h17"),g=-30);x("elec2",at("h17",.4),-24,dur=3.4);x("shipcreak",at("h17",.8),-18,dur=3.4,rate=.7);x("crane_roll",at("h18",.2),-23,dur=3.4)
# ---- we leave home
bed("factory",at("i01"),at("i03"),g=-25);[x("weld",at("i01",.2+1.5*i),-19,start=.5*i,dur=1.3) for i in range(3)];x("drill",at("i01",3),-24,dur=2);[x("weld",at("i02",.1+1.6*i),-15,start=.7*i,dur=1.4) for i in range(3)];x("crane_bang",at("i02",3.2),-15)
bed("jet7",at("i03"),at("i05"),g=-30,lo=300);x("elec1",at("i05",.1),-13,dur=2.4);x("rumble_up",at("i05",-.3),-10);bed("elec2",at("i05"),at("i07"),g=-28,hi=150);x("beeps",at("i06",1),-30,dur=2)
x("jet7",at("i07",.4),-13,dur=3.2,fi=1.6,lo=1500);x("rumble_up",at("i08",-1.4),-5);[x("whoosh2",at("i08",.35+.085*i),-7,wet=.3,pan=(-1)**i*.5) for i in range(15)];x("expl_space",at("i08",.4),-6,dur=2.6,fo=1.6);x("whoosh1",at("i09",-.2),-8,dur=4,fo=.8);bed("jet8",at("i09"),at("i10"),g=-15,start=6);x("impact",at("i09b"),-8,wet=.5,lo=900);x("jet6",at("i09b"),-12,start=4,dur=3.2,fo=.8)
[laser(at("i09b",o),-10,.4) for o in(.1,.55,.98)];[cannon(at("i09b",o),-7,q) for o,q in((.7,-.3),(1.25,.4),(1.7,-.6),(2.1,.5))];[x("expl_big",at("i09b",o),-5,dur=2.6,fo=1.6,pan=q) for o,q in((1.25,0),(2.0,.4),(2.6,-.3))]
bed("ocean",at("i12"),at("i13"),g=-10);x("jet6",at("i12",.6),-20,dur=2);x("thunder_far",at("i11"),-24,dur=2.6);bed("city",at("i13",1),at("i15"),g=-27,wet=.4);x("cym_swell",at("i13",-.4),-16,dur=4)
bed("crowd_murmur",at("i15"),at("i17"),g=-25);x("pencil3",at("i16",.5),-27,dur=2);x("gate_metal",at("i17"),-15,dur=3.4,fo=1);x("lightsup",at("i17",.6),-20,dur=3);[x("switch",at("i18",1.0+.16*i),-16,wet=.5) for i in range(5)];x("timp_e3",at("i18",.2),-12,dur=3.6,fo=2)
x("jet7",at("i19",.3),-17,start=8,dur=3.4,lo=1200);bed("wind_deep",at("i20"),at("j01"),g=-32,lo=300)
# ---- the Federation
bed("murmur_l",at("j02",.6),at("j07",-.1),g=-19,wet=.3);x("gong_pp",at("j02"),-11,dur=6,fo=4);x("purr",at("j04",.3),-22,dur=2,rate=.6);x("gull",at("j05",.2),-29,dur=1.6,rate=.5,lo=1500);x("purr",at("j06",.2),-20,dur=1.8,rate=.5)
bed("jet7",at("j07"),at("j08"),g=-22,lo=500);x("paper2",at("j08",1.0),-19,dur=1.6);x("jar",at("j09",.6),-21,dur=.8,hi=1200);bed("clock",at("j08"),at("j10"),g=-31)
bed("murmur_s",at("j10"),at("j11",.4),g=-24,wet=.3);x("thud",at("j10",3.0),-11,lo=500,wet=.6);x("gate_heavy",at("j11",.3),-5,dur=3,fo=.8,wet=.3);x("orchboom",at("j12",.1),-4,wet=.5)
a,b=at("j12"),at("j20",3.4);n=int((b-a)/.52);[x("thud",a+.52*i,-7-(0 if a+.52*i<at("j17") else 3),lo=650,wet=.35) for i in range(n)];[x("steel",a+.52*i+.05,-26,start=.4*(i%6),dur=.3,hi=800) for i in range(n)];[x("stones",a+4*i,-20,start=2*i,dur=3.9,lo=1800) for i in range(5)]
x("crane_roll",at("j15",.2),-15,dur=3);[x("impact",at("j15",.3+1.05*i),-8,dur=1.6,fo=.9) for i in range(3)];bed("elec2",at("j17"),at("j20"),g=-25,hi=120);x("elec1",at("j18",.2),-16,dur=2);x("shutter",at("j18",1.3),-13,start=2,dur=.4);x("steel",at("j19",2.2),-16,dur=1.4);x("thud",at("j19",2.3),-11);x("jet8",at("j20",.3),-24,start=5,dur=3,rate=1.4)
bed("wind_soft",at("j21"),at("j24"),g=-35);x("clock",at("j23",.4),-28);x("steps_gravel2",at("j24",.4),-27,dur=1.6,lo=3000);x("cheer1",at("j26",2.2),-28,start=3,dur=1.6,fi=.3,fo=1);x("paper2",at("j29",.1),-20,dur=1.4);x("thud",at("j32",.62),-1,wet=.4);x("paper1",at("j32",.7),-18,dur=1.0);x("gasp",at("j32",1.9),-23,dur=1.4)
# ---- the list
x("paper2",at("k01",.2),-18,dur=1.2);x("gong_pp",at("k02"),-9,dur=6,fo=4);bed("wind_howl",at("k02"),at("k04"),g=-23,start=4);bed("gull",at("k02"),at("k03"),g=-40,rate=.8)
x("rumble_up",at("k04",-.6),-7);x("stones",at("k04",.2),-9,dur=4.8,rate=.8);x("thunder_big",at("k04",.3),-14,dur=5,fo=1.5,lo=700);x("cym_swell",at("k05",.2),-16,dur=3);[x("impact",at("k05",1.0+.35*i),-15,dur=1.2,fo=.8,lo=1500) for i in range(3)];x("orchboom",at("k05",2.3),-5,wet=.6)
bed("gong_ff",at("k06"),at("k07"),g=-13,rate=1.5,start=1);x("timp_roll",at("k06",.6),-14,dur=5.6,fi=3,fo=.2,lo=600);x("ventdown",at("k07",1.0),-9,dur=3.4,fo=1.2);[x("switch",at("k07",1.5+.16*i),-22,wet=.4) for i in range(12)]
for i,s in enumerate(("k08","k09","k10","k11")):x("cheer1",at(s),-14,start=2.4*i,dur=C[s][1]+.3,fi=.25,fo=.5,rate=.92);x("cheer2",at(s,.2),-20,start=1.5*i,dur=C[s][1],fi=.3,fo=.5,rate=.8)
bed("murmur_l",at("k08"),at("k14"),g=-21,wet=.3);x("cheer1",at("k13"),-20,start=9,dur=2.4,fo=.8,rate=.9);bed("industfan",at("k14"),at("k15"),g=-32,lo=500);bed("elec2",at("k14"),at("k15"),g=-33,hi=150)
x("pencil3",at("k15",.5),-17,dur=1.8);bed("murmur_l",at("k15"),at("k17",1.5),g=-24,start=6,wet=.3,fo=1.5);x("cheer2",at("k15",.2),-25,dur=2.4);[x("pencil3",at("k16",.2+1.1*i),-19,start=.3*i,dur=1) for i in range(5)]
bed("murmur_l",at("k17",1.2),at("k18",2.0),g=-31,lo=500,fo=2);bed("wind_deep",at("k18"),at("k19"),g=-33,lo=300);x("chain",at("k19",.7),-14);x("switch",at("k19",1.3),-13);x("timp_e3",at("k19",1.8),-12,dur=4,fo=2)
bed("wind_howl",at("k20"),at("k21"),g=-20,start=4);x("jet7",at("k20"),-21,start=8,dur=2.8,lo=600);x("expl_space",at("k21",.2),-8,dur=4,fo=2.6,lo=900);bed("jet7",at("k21"),p.end-1.4,g=-24,start=4,lo=300,fo=2);x("thunder_far",at("k21",2),-18,dur=5,fo=3,lo=500)
p.music*=1.22;p.fx*=1.45
p.mix(cut=p.end-1.6)
