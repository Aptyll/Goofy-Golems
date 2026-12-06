def rot(pt,c,deg):
    a=math.radians(deg); dx,dy=pt[0]-c[0],pt[1]-c[1]
    return (c[0]+dx*math.cos(a)-dy*math.sin(a), c[1]+dx*math.sin(a)+dy*math.cos(a))
EL=(318,758); ER=(882,758); AL=-2; AR=-4
def rl(p): return rot(p,EL,AL)
def rr(p): return rot(p,ER,AR)
def mirror(poly): return [(1200-x,y) for x,y in reversed(poly)]

SOURCES += [
 (600,548,1.15,300),   # chest core
 (365,395,0.75,190),   # L shoulder cluster
 (840,380,1.0,230),    # R shoulder cluster
 (*rr((995,915)),0.95,230),   # R forearm cluster
 (*rl((285,1140)),0.55,150),  # L knuckles
 (*rr((915,1150)),0.65,160),  # R knuckles
 (600,414,0.55,90),    # visor
 (325,768,0.5,95),(875,768,0.5,95),  # elbows
 (600,790,0.55,170),   # waist
 (515,1060,0.35,90),(685,1060,0.35,90), # knees
]

chest=[(440,420),(520,392),(600,400),(680,392),(760,420),(805,500),(790,610),(730,690),(660,735),(540,735),(470,690),(410,610),(395,500)]
head=[(558,356),(642,356),(676,396),(668,450),(632,478),(568,478),(532,450),(524,396)]
shL=[(250,450),(285,385),(355,345),(440,352),(510,392),(528,455),(500,530),(430,575),(335,580),(268,540)]
uaL=[(280,520),(400,540),(380,650),(350,760),(258,752),(250,640)]
faL=[(232,745),(370,750),(400,820),(392,930),(352,1020),(232,1028),(190,940),(196,820)]
fsL=[(190,1010),(355,1004),(408,1040),(420,1115),(392,1185),(310,1215),(215,1205),(168,1150),(165,1065)]
abdomen=[(515,700),(685,700),(695,770),(650,815),(550,815),(505,770)]
pelvis=[(485,790),(600,778),(715,790),(748,845),(690,905),(600,942),(510,905),(452,845)]
thL=[(468,895),(592,905),(590,990),(572,1060),(462,1068),(440,985)]
snL=[(445,1055),(570,1052),(592,1130),(578,1236),(552,1266),(464,1270),(425,1160)]
ftL=[(450,1254),(566,1251),(590,1290),(604,1356),(376,1360),(394,1298)]
shR,uaR,faR,fsR,thR,snR,ftR=[mirror(x) for x in (shL,uaL,faL,fsL,thL,snL,ftL)]
faL=[rl(p) for p in faL]; fsL=[rl(p) for p in fsL]
faR=[(830,750),(968,745),(1010,815),(1018,935),(975,1028),(848,1020),(808,930),(800,820)]
fsR=[(800,1004),(965,1008),(1035,1060),(1040,1150),(990,1210),(890,1218),(808,1188),(780,1115),(792,1040)]
faR=[rr(p) for p in faR]; fsR=[rr(p) for p in fsR]
seedFL=[rl(p) for p in [(215,1182),(268,1190),(322,1188),(376,1172),(235,1062),(330,1058),(398,1112),(180,1110)]]
seedFR=[rr(p) for p in [(828,1180),(882,1190),(936,1186),(990,1172),(862,1060),(962,1064),(806,1112),(1022,1110)]]
seedFtL=[(410,1338),(470,1340),(535,1338),(590,1336),(500,1280),(430,1300)]
seedFtR=[(1200-x,y) for x,y in seedFtL]
core_socket=Polygon([(600,455),(650,500),(658,585),(600,642),(542,585),(550,500)])

# ---- background crystals (behind body)
cluster(350,410,-1.75,1.25,7,150,260,20,30,L_back,jitter=12)          # L shoulder (smaller)
cluster(845,400,-1.25,1.45,9,210,360,24,38,L_back,jitter=14)          # R shoulder hero cluster
cluster(478,378,-2.05,0.5,2,110,150,15,19,L_back,jitter=8,bright=0.7)
cluster(745,392,-1.15,0.5,2,120,170,15,20,L_back,jitter=8,bright=0.8)
cluster(*rr((1000,905)),-0.3+math.radians(AR),1.3,7,130,240,20,32,L_back,jitter=16)           # R forearm blades
cluster(*rl((200,880)),-2.9+math.radians(AL),0.9,4,70,120,12,18,L_back,jitter=10,bright=0.7)   # L forearm small

# ---- body, back to front
for p in (snL,snR): stone_part(p,density=95,dark=0.06,sy=0.7)
stone_part(ftL,dark=0.12,seeds=seedFtL); stone_part(ftR,dark=0.12,seeds=seedFtR)
for p in (thL,thR): stone_part(p,density=95,dark=0.03,sy=0.75)
stone_part(pelvis,density=100,sy=1.3)
stone_part(abdomen,density=80,shadow=False,sy=1.3)
stone_part(chest,density=118,cut=core_socket)
stone_part(head,seeds=[(600,374),(546,432),(654,432),(600,466)],shoff=(4,8),base_shift=0.04)
for p in (uaL,uaR): stone_part(p,density=88,sy=0.7)
for p in (faL,faR): stone_part(p,density=105,sy=0.75)
stone_part(fsL,base_shift=0.03,seeds=seedFL); stone_part(fsR,base_shift=0.03,seeds=seedFR)
for p in (shL,shR): stone_part(p,density=110,base_shift=0.05,shoff=(10,18))

# ---- front crystals
nubs(345,385,42,16,9,L_front,ang=-1.8)
nubs(835,375,55,18,12,L_front,ang=-1.3)
cluster(825,385,-1.45,0.9,4,90,150,13,19,L_front,jitter=10)
nubs(*rr((1003,905)),18,40,8,L_front,ang=-0.2,lmin=16,lmax=36)
# knuckle side shards (left: small accent; right: crystal gauntlet flowing from forearm)
for x,y,a,l in ((178,1080,-2.6,44),(170,1120,-2.9,34)):
    x,y=rl((x,y)); crystal(x,y,a+math.radians(AL),l,9,L_front)
cluster(*rr((1032,1110)),-0.15+math.radians(AR),1.0,5,70,130,13,20,L_back,jitter=10)
nubs(*rr((1030,1105)),14,34,7,L_front,ang=-0.1,lmin=14,lmax=30)
# ---- core
defs.append('<radialGradient id="sock" cx="600" cy="548" r="105" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffffff"/><stop offset="0.25" stop-color="#d8b8ff"/><stop offset="0.6" stop-color="#7a3ce0"/><stop offset="1" stop-color="#1c0a3a"/></radialGradient>')
L_fx.append('<circle cx="600" cy="548" r="150" fill="#a46bff" opacity="0.32" filter="url(#bigglow)"/>')
L_fx.append('<polygon points="%s" fill="url(#sock)" stroke="#120826" stroke-width="2"/>'%pts(core_socket))
# faceted gem
G=[(600,470),(636,508),(640,580),(600,626),(560,580),(564,508)]
Ti=[(600,500),(620,520),(621,568),(600,592),(579,568),(580,520)]
fcols=['#f2eaff','#b89aff','#6c3fe0','#4a28b8','#8d6bff','#d8c6ff']
for i in range(6):
    a,b=G[i],G[(i+1)%6]; c,d=Ti[(i+1)%6],Ti[i]
    L_fx.append('<polygon points="%s" fill="%s"/>'%(' '.join('%.1f,%.1f'%q for q in (a,b,c,d)),fcols[i]))
L_fx.append('<polygon points="%s" fill="#a37dff"/>'%' '.join('%.1f,%.1f'%q for q in Ti))
L_fx.append('<polygon points="600,500 620,520 600,545 580,520" fill="#ffffff" opacity="0.85"/>')
L_fx.append('<polygon points="600,545 621,568 600,592 579,568" fill="#5a2fd0" opacity="0.7"/>')
L_fx.append('<polygon points="610,522 618,540 612,560" fill="#6fe3ff" opacity="0.8"/>')
L_fx.append('<polygon points="%s" fill="none" stroke="#1c0f55" stroke-width="1.6"/>'%' '.join('%.1f,%.1f'%q for q in G))
for i in range(6):
    L_fx.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#efe6ff" stroke-width="0.9" opacity="0.6"/>'%(*G[i],*Ti[i]))
# small gems at socket base
for x,y,a,l in ((572,612,-2.2,26),(590,628,-1.9,20),(616,626,-1.2,22),(632,606,-0.9,24),(556,592,-2.6,18)):
    crystal(x,y,a,l,6,L_fx,glow=False)

# arcane-tech inlay: precision ring of glyph ticks around core
ring=[]
for i in range(48):
    a0=i*2*math.pi/48
    if i%12 in (0,): continue
    r0,r1=(118,128) if i%4==0 else (121,126)
    ring.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'%(600+math.cos(a0)*r0,548+math.sin(a0)*r0,600+math.cos(a0)*r1,548+math.sin(a0)*r1))
arcs=[]
for k in range(4):
    a0=k*math.pi/2+0.18; a1=a0+math.pi/2-0.36
    arcs.append('<path d="M%.1f,%.1f A112,112 0 0 1 %.1f,%.1f" fill="none"/>'%(600+math.cos(a0)*112,548+math.sin(a0)*112,600+math.cos(a1)*112,548+math.sin(a1)*112))
L_fx.append('<g stroke="#cfa8ff" stroke-width="2" opacity="0.55" filter="url(#glow)">%s%s</g>'%(''.join(ring),''.join(arcs)))
L_fx.append('<g stroke="#f3e9ff" stroke-width="1" opacity="0.7">%s%s</g>'%(''.join(ring),''.join(arcs)))

# visor
L_fx.append('<polygon points="560,408 600,400 640,408 636,422 600,428 564,422" fill="#0e0718"/>')
L_fx.append('<polygon points="568,411 600,405 632,411 629,417 600,422 571,417" fill="#c69bff" filter="url(#glow)"/>')
L_fx.append('<polygon points="576,412 600,408 624,412 600,417" fill="#f6efff"/>')
L_fx.append('<circle cx="600" cy="412.5" r="3.2" fill="#ffffff"/>')

# floating chips
chips=[]
for _ in range(0):
    x=random.uniform(860,1100); y=random.uniform(1300,1372)
    if Polygon(fsR).buffer(10).contains(Point(x,y)): continue
    crystal(x,y,random.uniform(0,2*math.pi),random.uniform(10,22),random.uniform(4,7),chips,glow=False)

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<radialGradient id="bg" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="#e4e2e7"/><stop offset="0.7" stop-color="#cfcdd4"/><stop offset="1" stop-color="#b9b6bf"/></radialGradient>
<radialGradient id="floor" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#2a2236" stop-opacity="0.55"/><stop offset="1" stop-color="#2a2236" stop-opacity="0"/></radialGradient>
<radialGradient id="fglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#9a63ff" stop-opacity="0.35"/><stop offset="1" stop-color="#9a63ff" stop-opacity="0"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="bigglow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0.2  0 0 0 0 0.18  0 0 0 0 0.25  0 0 0 0.06 0"/></filter>
{''.join(defs)}
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" filter="url(#grain)"/>
<ellipse cx="600" cy="1362" rx="470" ry="58" fill="url(#floor)"/>
<ellipse cx="760" cy="1340" rx="420" ry="70" fill="url(#fglow)"/>
<g id="back">{''.join(L_back)}</g>
<g id="body">{''.join(L_body)}</g>
<g id="front">{''.join(L_front)}</g>
<g id="fx">{''.join(L_fx)}</g>
<g id="chips">{''.join(chips)}</g>
</svg>'''
open('crystal-core-golem.svg','w').write(svg)
print(len(svg))
