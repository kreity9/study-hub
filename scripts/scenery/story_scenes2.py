def paw(x,y,z,s,m): disc(x,y,z-.12*s,.42*s,m,.05); [disc(x+a*s,y,z+b*s,.17*s,m,.05) for a,b in((-.48,.28),(-.18,.56),(.18,.56),(.48,.28))]
def scene35():   # Marcus's dog shelter: leashes on the wall, a toy dog in a basket, a desk with a thick folder and a collar
    paint('#9DB79B','#90AC8F'); robot(-4.5,1.6,.12,.82)
    # leashes on hooks
    box(-12.6,6.7,12.1,8.8,.3,.55,wood,bev=.05)
    for k in range(5):
        x=-15.9+k*1.65; m=FIVE[(0,1,2,4,3)[k]]; rod((x,6.6,12.),(x,6.,12.),.07,steel); d=2.1+(k%3)*.45
        pts=[(x+.42*math.sin(t*math.pi/14)*(1.15 if t<14 else 1),12.-d*(1-math.cos(t*math.pi/14))/2) for t in range(29)]; [rod((a,6.02,b),(c,6.02,e),.075,m) for (a,b),(c,e) in zip(pts,pts[1:])]
        rod((x+.05,5.95,12.-d),(x+.05,5.95,12.-d-.7),.07,m); ring(x+.05,12.-d-.9,.17,.05,brass,None,5.95)
    # a basket with a brown toy dog
    B=-12.8; wk=tint('wicker','#C08C4E',.9); wk2=tint('wicker2','#A87439',.9)
    for r in range(6):
        n=34; R0=2.75+.09*r
        for k in range(n): a=2*math.pi*k/n; ball(B+R0*math.cos(a),3.6+R0*.62*math.sin(a),.25+r*.3,.27,(wk,wk2)[(k+r)%2],None,(1,.8,.68))
    rod((B,3.6,.1),(B,3.6,.2),2.,wk2,seg=30); ball(B,3.6,.95,2.45,FIVE[1],None,(1,.6,.33))
    fur,furd=tint('fur','#8F5B34',.95),tint('fur2','#6E4124',.95); nose=tint('nose','#1C1512',.3); lite=tint('fur3','#D3A878',.95)
    ball(B+.25,3.5,2.3,1.35,fur,None,(1.05,.8,.95)); ball(B+.25,2.6,2.2,.8,lite,None,(1,.5,1.1)); ball(B-.05,2.95,4.15,1.16,fur,None,(1.08,.95,.95)); ball(B-.05,2.05,3.85,.58,lite,None,(1.1,.9,.8)); ball(B-.05,1.6,4.08,.2,nose,None,(1.25,.8,.85))
    [ball(B-.05+q*.42,2.02,4.45,.15,nose) for q in(-1,1)]; [ball(B-.05+q*.42+.05,1.89,4.5,.045,cream) for q in(-1,1)]; [ball(B-.05+q*1.2,2.9,3.95,.42,furd,None,(.75,.6,1.95)) for q in(-1,1)]
    [ball(B+.2+q*.75,2.45,1.75,.42,fur,None,(1,1.2,.8)) for q in(-1,1)]; ring(B-.02,3.22,.001,.001,steel); rod((B-.02,2.95,3.05),(B-.02,2.95,3.25),.86,FIVE[0],seg=28); disc(B-.02,2.02,2.92,.2,gold,.05)
    # desk
    counter('DOG SHELTER',FIVE[1],tint('bluep','#18507F',.7),size=.74); laptop(2.1)
    for k,(m,h) in enumerate(((cream,.7),)): box(5.15,1.9,3.8+h/2,1.8,2.1,h,m,bev=.02); [box(5.15,.84,3.9+j*.13,1.76,.02,.03,tint('pg','#CDBE9C',.9)) for j in range(5)]
    [box(5.15,1.9,z,2.05,2.3,.09,FIVE[2],bev=.03) for z in(3.81,4.55)]; box(4.13,1.9,4.18,.1,2.3,.8,FIVE[2],bev=.03); box(5.15,.72,4.18,.9,.03,.34,FIVE[2],bev=.02)
    E=empty((7.,1.6,3.95)); n=26   # a red collar lying on the desk
    for k in range(n): a=2*math.pi*k/n; e=empty((.72*math.cos(a),.62*math.sin(a),0),a); e.parent=E; box(0,0,.05,.08,.2,.36,FIVE[0],e,bev=.02)
    box(0,-.68,.05,.42,.1,.44,brass,E,bev=.03); disc(.42,-.7,-.02,.17,gold,.05,E); pot_plant(-.35,2.7,3.76,.62)
    # right: posters, a food bag, bowls and a ball
    frame(10.7,10.4,3.4,4.,tint('pos','#F1D9A6',.9)); paw(10.7,6.15,10.7,1.9,FIVE[0]); box(10.7,6.18,9.05,2.,.03,.12,ink)
    frame(14.6,10.8,2.9,2.7,tint('pos2','#CFE3EE',.9)); [rod((14.05,6.16,10.7),(15.15,6.16,10.7),.13,cream)]; [ball(14.6+q*.62,6.14,10.7+u*.14,.2,cream,None,(1,.4,1)) for q in(-1,1) for u in(-1,1)]
    frame(14.6,7.6,2.9,2.1,tint('pos3','#CFE0C4',.9)); [box(14.6,6.18,8.1-k*.36,1.9-(k%2)*.5,.03,.09,ink) for k in range(4)]
    bg_=tint('bag','#D9573A',.7); box(14.6,4.2,2.,2.9,1.6,4.,bg_,bev=.3,seg=4); box(14.6,4.2,4.15,2.7,.5,.5,tint('bagt','#B8432A',.7),bev=.08); box(14.6,3.36,2.1,2.1,.05,1.9,cream,bev=.05); paw(14.6,3.3,2.4,1.05,FIVE[1]); label('FOOD',14.6,3.3,1.45,.42)
    for x,m,f in((10.,FIVE[1],tint('kib','#7A4A28',.95)),(12.1,steel,tint('wat','#8EC5E0',.15))): rod((x,2.2,0),(x,2.2,.65),.98,m,r2=.74,seg=30); rod((x,2.2,.62),(x,2.2,.67),.64,f,seg=30)
    ball(12.5,.2,.42,.42,FIVE[2]); ring(12.5,.42,.3,.04,cream,None,-.1)

def scene36():   # Yusuf's boat rental: a wooden hut by the lake, kayaks on a rack, paddles and life vests on the wall
    paint('#A67C52','#98704A'); robot(-4.5,1.6,.12,.82)
    # kayak rack
    X=-12.6
    for a in(-2.6,2.6): box(X+a,4.6,4.4,.35,.35,8.8,wood2,bev=.04); box(X+a,4.2,.15,.5,3.,.3,wood2,bev=.04)
    for k,(z,m) in enumerate(((1.75,FIVE[2]),(4.35,FIVE[0]),(6.95,FIVE[3]))):
        for a in(-2.6,2.6): box(X+a,3.7,z-.72,.3,2.2,.26,wood,bev=.04)
        ball(X,3.6,z,1.,m,None,(4.3,.95,.62)); E=tilt(X-.1,2.98,z+.34,-.75,0,0); ball(0,0,0,1.,tint('rim2','#1D2529',.5),E,(1.12,.42,.1)); ball(0,-.02,.05,.86,tint('seat','#0F1416',.9),E,(1.1,.38,.08))
        rod((X-3.3,2.92,z+.02),(X-1.6,2.68,z+.02),.05,cream); rod((X+1.5,2.68,z+.02),(X+3.3,2.92,z+.02),.05,cream); [ring(X+q*4.15,z+.05,.13,.045,dark,None,3.55) for q in(-1,1)]
    # window with the lake
    wx,wz=1.9,10.; box(wx,6.75,wz,7.,.3,4.6,wood2,bev=.05); box(wx,6.6,wz+.95,6.4,.1,2.1,mat('sky',lin('#BFE0F0'),.9,emit=.55)); box(wx,6.58,wz-1.05,6.4,.1,1.9,mat('lake',lin('#3C86AE'),.4,emit=.3))
    plate([(-3.2,0),(-2.6,.7),(-1.7,.35),(-.8,1.05),(.3,.4),(1.3,.85),(2.3,.3),(3.2,.6),(3.2,-.1),(-3.2,-.1)],wx,6.5,wz-.1,.05,mat('hill',lin('#5E8F6B'),.9,emit=.2),None,0)
    [box(wx-1.9+k*1.05+(.4 if k%2 else 0),6.5,wz-.65-(k%3)*.45,1.1,.03,.06,mat('wave',lin('#A9D4E8'),.6,emit=.4)) for k in range(4)]
    E=empty((wx+1.5,6.45,wz-.55)); plate([(-.6,.16),(.6,.16),(.42,-.1),(-.42,-.1)],0,0,0,.05,FIVE[0],E,0); plate([(0,.25),(0,1.35),(.6,.25)],0,0,0,.05,cream,E,0)
    box(wx,6.42,wz,.16,.12,4.2,wood,bev=.02); box(wx,6.42,wz,6.5,.12,.16,wood,bev=.02); box(wx,6.2,wz-2.4,7.4,.8,.22,wood,bev=.04)
    counter('BOAT RENTAL',tint('teal','#2B7E84',.6),tint('tealp','#226A70',.7),size=.74); laptop(1.6)
    for k in range(6): E=empty((4.75+(k%3-1)*.05,1.5,3.8+k*.1),(-.1,.08,-.04,.11,-.07,.04)[k]); box(0,0,.04,1.75,1.15,.08,(cream,tint('env','#E6D3AE',.9))[k%2],E,bev=.01)
    E=empty((4.75,1.5,4.36),.04); [rod((q*.86,.55,.05),(0,-.05,.05),.018,ink,E) for q in(-1,1)]; box(.0,-.05,.06,.26,.26,.03,FIVE[0],E,bev=.02)
    bell(7.1,1.5); cup(-.5,2.7,3.76,FIVE[2])
    # right: paddles and life vests
    for k,(x,m) in enumerate(((9.2,FIVE[0]),(10.5,FIVE[1]),(11.8,FIVE[2]))):
        rod((x,6.3,3.6),(x,6.3,11.4),.09,wood,seg=14)
        for z,q in((3.4,-1),(11.6,1)): plate([(-.12,-q*.35),(-.42,q*.25),(-.44,q*1.),(0,q*1.35),(.44,q*1.),(.42,q*.25),(.12,-q*.35)][::q],x,6.3,z,.1,m,None,.03)
        rod((x-.35,6.55,8.6),(x-.35,6.05,8.6),.06,steel); rod((x+.35,6.55,8.6),(x+.35,6.05,8.6),.06,steel)
    def vest(x,z,m):
        rod((x,6.7,z+3.05),(x,5.9,z+3.05),.08,steel)
        for q in(-1,1): plate([(q*.08,0),(q*1.15,0),(q*1.2,1.5),(q*.86,2.),(q*.98,2.9),(q*.45,3.),(q*.3,1.9),(q*.08,1.5)][::q],x,6.05,z,.5,m,None,.14); [box(x+q*.62,5.77,z+h,1.,.05,.17,tint('strap','#22313A',.7)) for h in(.45,1.15)]; box(x+q*.66,5.77,z+2.2,.4,.05,.24,cream)
        [box(x,5.74,z+h,.34,.1,.3,brass,bev=.03) for h in(.45,1.15)]
    vest(14.8,8.7,tint('orange','#E8792B',.7)); vest(14.8,4.6,FIVE[2])
    # a rope on the floor, a bucket and a ring buoy against the wall
    for j in range(3): rod((13.4,2.,.14+j*.25),(13.4,2.,.18+j*.25),.001,cream); [ball(13.4+(.95-j*.06)*math.cos(a),2.+(.66-j*.05)*math.sin(a),.15+j*.25,.17,tint('rope','#D9C18E',.9)) for a in np.arange(0,2*math.pi,.17)]
    rod((10.2,3.,0),(10.2,3.,1.7),.72,FIVE[1],r2=.95,seg=28); ring(10.2,1.72,.93,.05,steel,None,3.)

def scene37():   # Mei's apartment building: a wall of small mailboxes, the desk with a handbook and keys, a red toolbox
    paint('#C9B48E','#BDA781'); robot(-4.5,1.6,.12,.82)
    # mailboxes behind the desk
    mb=tint('mbox','#8D7A55',.4,metal=.5); mb2=tint('mbox2','#A8925F',.35,metal=.6); box(3.45,6.6,9.75,10.4,.7,5.6,tint('mframe','#5F5138',.6),bev=.08)
    for r in range(4):
        for c in range(7): x=3.45-4.29+c*1.43; z=7.75+r*1.33; box(x,6.2,z,1.3,.12,1.2,(mb,mb2)[(r+c)%2],bev=.04); box(x,6.12,z+.28,.75,.05,.13,dark); box(x-.2,6.12,z-.2,.5,.04,.24,cream); ball(x+.4,6.1,z-.2,.09,brass)
    [plate([(-.4,0),(.4,0),(.45,.62),(-.35,.62)],3.45-4.29+c*1.43,6.05,7.95+r*1.33,.04,cream,None,0) for c,r in((1,2),(4,0),(5,3))]
    counter('BUILDING OFFICE',FIVE[3],tint('panel','#3E7F56',.75),size=.62); laptop(1.6)
    box(4.95,1.7,4.24,2.2,2.2,.82,cream,bev=.02); [box(4.95,.59,3.95+j*.13,2.1,.02,.03,tint('pg','#CDBE9C',.9)) for j in range(5)]; [box(4.95,1.7,z,2.35,2.35,.1,FIVE[1],bev=.03) for z in(3.82,4.7)]; box(3.8,1.7,4.26,.1,2.35,.9,FIVE[1],bev=.03); [box(6.1,1.+j*.5,4.3-j*.1,.3,.3,.05,FIVE[(0,2,4)[j]]) for j in range(3)]
    # a small stand with a ring of keys on its hook
    box(7.1,1.7,3.84,1.3,1.1,.16,wood2,bev=.04); rod((7.1,1.9,3.9),(7.1,1.9,6.),.09,wood2,seg=14); rod((7.1,1.9,5.9),(7.1,1.2,5.9),.06,brass); ring(7.1,5.52,.36,.045,steel,None,1.3)
    for a,m in((-.42,brass),(0,FIVE[0]),(.42,steel)): K=tilt(7.1+.36*math.sin(a),1.22-.06*abs(a),5.52-.36*math.cos(a),0,-a*.8,0); ring_=disc(0,0,-.2,.2,m,.07,K,20); box(0,0,-.72,.1,.07,.72,m,K); [box(.1,0,-.8-j*.17,.14,.07,.09,m,K) for j in range(2)]
    # left: three recycling bins with lids, a notice board
    for k,(x,c) in enumerate(((-15.4,FIVE[1]),(-12.7,FIVE[3]),(-10.,dark))):
        box(x,3.8,2.2,2.2,2.,3.7,c,bev=.12); box(x,3.6,4.2,2.4,2.4,.36,c,bev=.1); box(x,2.35,4.2,1.1,.16,.16,steel,bev=.03); box(x,2.76,2.5,1.2,.05,1.2,cream,bev=.03); [rod((x+q*.85,2.95,.32),(x+q*1.1,2.95,.32),.32,tint('tyre','#15191B',.8),seg=20) for q in(-1,1)]
        disc(x,2.72,2.5,.36,c,.03) if k else [box(x,2.72,2.75-j*.25,.8,.02,.08,ink) for j in range(3)]
    board(-12.7,10.,8.2,4.4); [box(-15.2+k*2.5,6.22,10.2+(k%2)*.3,1.8,.04,2.3,(cream,tint('pos2','#CFE3EE',.9),cream)[k],bev=.01) for k in range(3)]; [box(-15.2+k*2.5,6.19,10.9+(k%2)*.3-j*.36,1.2-(j%2)*.3,.02,.08,ink) for k in range(3) for j in range(4)]; [ball(-15.2+k*2.5,6.15,11.25+(k%2)*.3,.13,FIVE[(0,2,1)[k]]) for k in range(3)]
    # right: a door with a number, a plant, the toolbox
    box(12.8,6.7,4.9,4.6,.3,9.9,wood2,bev=.06); box(12.8,6.5,4.7,3.8,.2,9.3,tint('door','#4E7C8C',.6),bev=.05); [box(12.8+q*.88,6.38,z,1.3,.06,h,tint('door2','#5E8E9E',.6),bev=.05) for q in(-1,1) for z,h in((2.6,3.6),(6.4,3.1))]; ball(14.35,6.2,4.5,.2,brass); box(12.8,6.36,8.7,1.1,.06,.7,brass,bev=.03); label('3B',12.8,6.3,8.7,.5)
    pot_plant(16.2,4.2,0,1.15); toolbox(11.2,1.6); spanner(9.2,.8,.06,.9)

def scene38():   # Kofi's school kitchen: a steel counter with a big soup pot, a box of recipe cards, jars and apples
    paint('#D5DAD2','#C8CEC6'); robot(-4.5,1.6,.12,.82); chrome=tint('chrome','#A9B7BE',.3,metal=.6); chr2=tint('chrome2','#8D9DA5',.35,metal=.6)
    # left: the stove with an oven door, a hood, ladles on a rail
    X=-12.9; box(X,4.8,2.2,7.2,3.2,4.4,chr2,bev=.1); box(X,3.16,2.,5.6,.1,2.5,dark,bev=.08); box(X,3.1,2.,4.6,.05,1.7,tint('ovw','#2E2621',.2),bev=.05); rod((X-2.4,2.9,3.5),(X+2.4,2.9,3.5),.1,chrome); [rod((X-2.7+k*1.08,3.2,4.),(X-2.7+k*1.08,3.,4.),.2,dark,seg=16) for k in range(6)]
    for a in(-1.8,1.8): rod((X+a,4.6,4.4),(X+a,4.6,4.52),1.05,dark,seg=28)
    rod((X-1.8,4.6,4.52),(X-1.8,4.6,5.7),1.,FIVE[1],seg=30); rod((X-1.8,4.6,5.7),(X-1.8,4.6,5.85),1.05,FIVE[1],seg=30); ball(X-1.8,4.6,5.98,.18,dark); rod((X+1.8,4.6,4.52),(X+1.8,4.6,5.1),1.05,dark,seg=30); rod((X+1.8,3.7,4.85),(X+2.7,2.2,5.05),.12,wood)
    plate([(-3.7,0),(3.7,0),(3.7,.5),(1.4,2.6),(-1.4,2.6),(-3.7,.5)],X,5.,10.2,2.6,chrome,None,.06); box(X,5.2,14.4,2.6,2.2,3.6,chr2,bev=.05)
    rod((X-3.3,6.5,9.3),(X+3.3,6.5,9.3),.09,steel)
    for k in range(4): x=X-2.5+k*1.65; h=1.6+(k%2)*.35; rod((x,6.4,9.3),(x,6.4,9.3-h),.07,chrome); (ball(x,6.3,9.3-h-.25,.42,chrome,None,(1,.7,.75)) if k%2==0 else plate([(-.34,0),(-.4,-.95),(.4,-.95),(.34,0)],x,6.35,9.3-h,.07,chrome,None,.02))
    # steel counter
    x=3.45; box(x,2.3,3.6,9.4,3.4,.32,chrome,bev=.06); [box(x+a,2.3+b,1.72,.3,.3,3.44,chr2,bev=.03) for a in(-4.4,4.4) for b in(-1.4,1.4)]; box(x,2.3,.95,8.8,2.9,.16,chrome,bev=.03); laptop(1.1)
    box(3.75,1.4,4.2,1.7,1.4,.86,wood,bev=.05); box(3.75,2.12,4.75,1.7,.12,1.5,wood,bev=.04); [box(3.75,.95+k*.2,4.62+.03*(k%3),1.35,.04,.9,(cream,tint('cd','#F0DDB4',.9))[k%2]) for k in range(5)]; box(3.6,.93,5.02,.5,.05,.24,FIVE[0]); box(3.75,.67,4.18,1.1,.05,.4,cream,bev=.02); label('CARDS',3.75,.63,4.18,.26)
    px=6.4; rod((px,2.2,3.76),(px,2.2,5.9),1.4,chr2,seg=36); rod((px,2.2,5.85),(px,2.2,6.02),1.48,chrome,seg=36); [box(px+q*1.55,2.2,5.2,.4,.7,.2,dark,bev=.06) for q in(-1,1)]; rod((px+.5,2.4,5.6),(px+1.35,2.7,7.9),.08,wood); box(px,.79,4.75,1.,.03,.5,cream,bev=.03); label('SOUP',px,.75,4.75,.32)
    for k,(a,c) in enumerate(((.6,FIVE[1]),(3.,FIVE[3]),(6.1,steel))): rod((a,2.,1.03),(a,2.,2.05+.2*(k%2)),.92,c,r2=1.05,seg=30)
    # right: shelves with jars, a crate of apples
    fills=(tint('rice','#EFE8D4',.8),tint('lent','#C8622E',.8),tint('pea','#7FA04A',.8),tint('corn','#E9BE45',.8),tint('bean','#6A3B2C',.8))
    for r,z in enumerate((6.7,9.7)): shelf(12.6,z,8.2); [ (jar(9.3+k*1.65,6.,z+.11,1.75+.2*((k+r)%2),.6,fills[(k*2+r)%5],wood),box(9.3+k*1.65,5.4,z+.8,.75,.03,.5,cream,bev=.02)) for k in range(5)]
    def apples(x,y,z,n,w,d,seed): q=random.Random(seed); [(ball(x+(c-(n-1)/2)*w/n,y+(j-.5)*d/2,z+q.random()*.16,.4,(FIVE[0],FIVE[0],tint('gapple','#8DB04A',.5))[q.randrange(3)]),rod((x+(c-(n-1)/2)*w/n,y+(j-.5)*d/2,z+.36),(x+(c-(n-1)/2)*w/n+.06,y+(j-.5)*d/2,z+.66),.035,wood2)) for c in range(n) for j in range(2)]
    crate(13.7,2.4,0,3.4,2.,1.6); apples(13.7,2.4,1.5,4,3.2,1.8,3); crate(10.2,3.2,0,2.6,1.9,1.4); [ball(9.4+k*.8,2.8+(k%2)*.6,1.45,.48,tint('potato','#C49A62',.9),None,(1.15,.9,.8)) for k in range(3)]
