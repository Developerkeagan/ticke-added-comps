// cast.js - the people of Small Bones. LP.cast('odrun') gives one shared instance; LP.cast('odrun','2') another.
(()=>{const C=LP.CAST={
 wanjiru:{sex:'f',outfit:'jacket',top:'#3f6b63',shirt:'#e6dcc8',skin:'#8a5f48',hair:['bun','#17100d'],pants:'#2c3040',lip:'#7a3434',badge:'#c94b3b',seed:3},
 gil:{outfit:'shirt',top:'#7d93b8',rolled:1,skin:'#d9a27c',hair:['side','#5b3a24'],glasses:1,headset:1,badge:'#3f6b8a',seed:4},
 director:{outfit:'suit',top:'#2d3850',shirt:'#e9e6de',tie:'#a03f38',skin:'#b98560',hair:['grey','#a5a5a5'],seed:6},
 ilse:{sex:'f',outfit:'labcoat',top:'#dde2e6',shirt:'#8a2f3a',skin:'#d9a98a',hair:['bob','#8f8a88'],glasses:1,seed:15},
 reyes:{outfit:'longcoat',top:'#5a4632',shirt:'#3a4238',skin:'#b58668',hair:['crop','#6e6a66'],beard:'#6e6a66',bulk:1.13,jaw:1.06,seed:16},
 tunde:{outfit:'hoodie',top:'#c78a2a',skin:'#5a3522',hair:['afro','#15100e'],pants:'#33405c',seed:17,h:.97},
 odrun:{head:'oorin',old:1,outfit:'robe',top:'#6b5a4a',shirt:'#a08a6c',trim:'#8a4a30',mantle:'#574536',skin:'#9d96ae',nf:3,fingers:1.5,dims:{neck:1.58,head:1.72},bulk:.84,h:1.2,seed:10},
 odrunSuit:{head:'oorin',old:1,dome:1,outfit:'robe',top:'#8a8f99',shirt:'#b9a383',trim:'#c0622e',mantle:'#5f6570',gloves:'#4a505c',skin:'#9d96ae',nf:3,fingers:1.4,dims:{neck:1.58,head:1.72},bulk:.9,h:1.2,seed:10},
 tessim:{head:'tess',arms4:1,outfit:'robe',top:'#5c6b3f',shirt:'#cfc29c',trim:'#a08a4a',skin:'#7f916c',h:.92,seed:14}};
 const mix=['#33465c','#6b3d3a','#4a5a3c','#5b5670','#2f4a52','#7a5a3a'],sk=['#e0b092','#c98d68','#a56c48','#7a4a30','#5a3522','#efc6a6','#b98560'],hr=['#1a1412','#5b3a24','#8a5a34','#2a1c14','#b9793c','#6e6a66'],hs=['short','side','crop','long','bob','pony','afro','bun'];
 LP.extra=(i,o={})=>{const f=i%2;return LP.person({sex:f?'f':'m',outfit:['shirt','jacket','suit','hoodie','shirt','labcoat'][i%6],top:i%6===5?'#dfe4e8':i%6===0?['#8fa6c4','#c9c2b0'][i%2]:mix[(i*5)%6],shirt:'#d9d6cf',tie:i%6===2?mix[i%6]:0,skin:sk[(i*3)%7],hair:[f?hs[3+i%5]:hs[i%3],hr[(i*5)%6]],pants:['#2b2f38','#3a3f52','#4a4036'][i%3],beard:!f&&i%4===0?hr[(i*5)%6]:0,glasses:i%5===2,badge:['#c94b3b','#3f6b8a'][i%2],seed:20+i,bulk:.96+.12*KIT.hash(i),h:.95+.09*KIT.hash(i,2),...o})};
 LP.worker=(i,o={})=>LP.extra(i,{outfit:'hivis',top:i%4===3?'#d6e02e':'#f0701c',under:'#28323f',shirt:'#d9d6cf',hair:['crop',hr[(i*5)%6]],hat:'hard',hatColor:['#f2b01e','#e8e4da','#f2b01e','#3f7fb8'][i%4],boots:1,shoes:'#5a4028',pants:'#2f3b50',gloves:i%3?'#c9a56a':0,badge:0,glasses:0,tie:0,...o});
 LP.watcher=(i,o={})=>LP.person({head:'oorin',lens:i%2,outfit:'robe',top:['#3c4a6b','#34506a','#4b4470'][i%3],shirt:'#8798b8',trim:'#c0622e',mantle:'#2b3450',skin:['#a7a3c2','#9aa8bd','#b3a3b8'][i%3],nf:3,fingers:1.5,dims:{neck:1.58,head:1.72},bulk:.84+.06*KIT.hash(i),h:1.14+.12*KIT.hash(i,1),seed:40+i,...o});
 LP.delegate=(i)=>[()=>LP.person({head:'bruul',outfit:'robe',top:'#4a2459',shirt:'#c79a4a',trim:'#b8862e',mantle:'#5f2d70',skin:'#b07a2c',bulk:1.45,h:1.15,seed:11+i}),()=>LP.person({head:'orn',outfit:'robe',top:'#6e2a26',shirt:'#cdb98c',trim:'#b8862e',skin:'#41708f',bulk:.9,seed:12+i}),()=>LP.person({head:'tam',outfit:'robe',top:'#1f4a4c',shirt:'#8fb8b0',trim:'#5fa89c',skin:'#86aca6',bulk:.72,h:1.12,seed:13+i}),()=>LP.watcher(i),()=>LP.hask(),()=>LP.person({head:'tess',arms4:1,outfit:'robe',top:'#6b4a2a',shirt:'#cfc29c',trim:'#a08a4a',skin:'#94815f',h:.9,seed:15+i})][i%6]();
 const made={};LP.cast=(n,k='')=>made[n+k]||(made[n+k]=LP.person(C[n]));
})();
