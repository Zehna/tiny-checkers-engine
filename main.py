import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
SQ=["abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
RC=[(i//4,(i%4)*2+(i//4)%2)for i in range(32)]
MP={rc:i for i,rc in enumerate(RC)}
S4=[tuple(MP.get((r+a,c+b),-1)for a,b in((1,-1),(1,1),(-1,-1),(-1,1)))for r,c in RC]
J4=[tuple(MP.get((r+2*a,c+2*b),-1)for a,b in((1,-1),(1,1),(-1,-1),(-1,1)))for r,c in RC]
CN=sum(1<<i for i,(r,c)in enumerate(RC)if 2<=r<=5 and 2<=c<=5)
INF=999999;TT={};KL=[None]*64;BC=int.bit_count;BL=int.bit_length
def gen(bm,bk,wm,wk,sd):
 occ=bm|bk|wm|wk;me=(wm|wk)if sd else(bm|bk);op=(bm|bk)if sd else(wm|wk);km=wk if sd else bk;ca=[];mv=[];x=me
 while x:
  b=x&-x;s=BL(b)-1;x^=b;ik=bool(km&b);ds=(0,1,2,3)if ik else((2,3)if sd else(0,1))
  for d in ds:
   m=S4[s][d];j=J4[s][d]
   if j>=0 and(op&(1<<m))and not(occ&(1<<j)):
    st=[(1<<m,j,[s,j])]
    while st:
     cp,la,pt=st.pop();pr=(not ik)and((sd and la<4)or(not sd and la>27));ex=0
     if not pr:
      for d2 in ds:
       m2=S4[la][d2];j2=J4[la][d2]
       if j2>=0 and(op&(1<<m2))and not(cp&(1<<m2))and(not(occ&(1<<j2))or j2==s):st.append((cp|(1<<m2),j2,pt+[j2]));ex=1
     if not ex:ca.append((s,la,cp,pr,pt))
  if not ca:
   for d in ds:
    m=S4[s][d]
    if m>=0 and not(occ&(1<<m)):mv.append((s,m,0,(not ik)and((sd and m<4)or(not sd and m>27)),[s,m]))
 return(ca,1)if ca else(mv,0)
def ap(bm,bk,wm,wk,sd,mv):
 s,e,cp,pr,_=mv;sb=1<<s;eb=1<<e;p=[bm,bk,wm,wk];i=sd*2;p[i+1]^=0 if p[i]&sb else sb
 if p[i]&sb:p[i]^=sb;p[i+(1 if pr else 0)]|=eb
 else:p[i+1]|=eb
 o=2-i;p[o]&=~cp;p[o+1]&=~cp;return p
def ev(bm,bk,wm,wk,sd):
 nb,nw,kb,kw=BC(bm),BC(wm),BC(bk),BC(wk)
 sc=(nb-nw)*100+(kb-kw)*165+(BC(bm&CN)-BC(wm&CN))*10+(BC(bk&CN)-BC(wk&CN))*14+(BC(bm&15)-BC(wm&(15<<28)))*12
 x=bm
 while x:l=x&-x;sc+=((BL(l)-1)>>2)*5;x^=l
 x=wm
 while x:l=x&-x;sc-=(7-((BL(l)-1)>>2))*5;x^=l
 t=nb+nw+kb+kw
 if sc>50:sc+=(24-t)*2
 elif sc<-50:sc-=(24-t)*2
 return-sc if sd else sc
def qs(bm,bk,wm,wk,sd,a,b,pl):
 global nd;nd+=1;mvs,ic=gen(bm,bk,wm,wk,sd)
 if not mvs:return-50000+pl
 if not ic:return ev(bm,bk,wm,wk,sd)
 st=ev(bm,bk,wm,wk,sd)
 if st>=b:return b
 if st>a:a=st
 for mv in sorted(mvs,key=lambda m:-BC(m[2])):
  v=-qs(*ap(bm,bk,wm,wk,sd,mv),1-sd,-b,-a,pl+1)
  if v>=b:return b
  if v>a:a=v
 return a
def ab(bm,bk,wm,wk,sd,dp,a,b,pl):
 global nd,stp;nd+=1
 if stp or nd>=lim:stp=1;return 0
 if dp<=0:return qs(bm,bk,wm,wk,sd,a,b,pl)
 k=(bm,bk,wm,wk,sd);e=TT.get(k);bmv=e[3]if e else None
 if e and e[0]>=dp:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>a:a=e[2]
  elif e[1]==2 and e[2]<b:b=e[2]
  if a>=b:return e[2]
 mvs,ic=gen(bm,bk,wm,wk,sd)
 if not mvs:return-50000+pl
 kl=KL[pl];mvs.sort(key=lambda m:(0 if m[4]==bmv else 1,-BC(m[2]),0 if m[3]else 1,0 if m[4]==kl else 1))
 oa,bv,best=a,-INF,mvs[0]
 for mv in mvs:
  v=-ab(*ap(bm,bk,wm,wk,sd,mv),1-sd,dp-1,-b,-a,pl+1)
  if stp:return 0
  if v>bv:bv,best=v,mv
  if v>a:a=v
  if a>=b:
   if not ic:KL[pl]=mv[4]
   break
 if len(TT)>80000:TT.clear()
 TT[k]=(dp,0 if oa<bv<b else(1 if bv>=b else 2),bv,best[4])
 return bv
def pick(pos,leg):
 global nd,stp,lim
 if len(leg)==1:return leg[0]
 p=pos.split();sd=1 if p[1]=="w"else 0;bm=bk=wm=wk=0
 for i,c in enumerate(p[0]):
  if c=="b":bm|=1<<i
  elif c=="B":bk|=1<<i
  elif c=="w":wm|=1<<i
  elif c=="W":wk|=1<<i
 mvs,_=gen(bm,bk,wm,wk,sd);lm={"".join(SQ[x]for x in m[4]):m for m in mvs};cs=[lm[s]for s in leg if s in lm]
 if not cs:return leg[0]
 nd,stp,lim,best=0,0,22000,cs[0]
 for dp in range(1,16):
  bv,cb=-INF,best
  for mv in sorted(cs,key=lambda m:(0 if m==best else 1,-BC(m[2]),0 if m[3]else 1)):
   v=-ab(*ap(bm,bk,wm,wk,sd,mv),1-sd,dp-1,-INF,INF,1)
   if stp:break
   if v>bv:bv,cb=v,mv
  if stp:break
  best=cb
  if bv>40000:break
 return"".join(SQ[x]for x in best[4])
def post(pa,bo):
 with R.urlopen(R.Request(U+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"}))as s:return json.load(s)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":pick(g["position"],g["legal_moves"])})
