import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:raise SystemExit(p+": "+str(e))
D=((1,-1),(1,1),(-1,-1),(-1,1))
def ix(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
NB=[];JB=[];MT=[];KT=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 NB.append([ix(r+a,f+b) for a,b in D])
 JB.append([(ix(r+a,f+b),ix(r+2*a,f+2*b)) for a,b in D])
 MT.append(5*r+(4 if 2<=f<=5 else 0)+(8 if r==0 else 0)-(3 if f in(0,7) else 0))
 KT.append(12-(abs(2*r-7)+abs(2*f-7))//2)
T={};H=[0]*1024;N=[0];LIM=20000;K=[[0,0]for _ in range(64)]
class X(Exception):pass
def jm(b,i,p,s,pa,ca,o):
 f=0
 for d in range(4):
  if abs(p)<2 and d//2==(s>0):continue
  m,l=JB[i][d]
  if m>=0 and l>=0 and b[l]==0 and b[m] and (b[m]>0)!=(s>0):
   f=1
   q=2 if p==1 and l//4==7 else -2 if p==-1 and l//4==0 else p
   v=b[m];b[m]=0;b[i]=0;b[l]=q
   if q!=p:o.append((pa+(l,),ca+((m,v),),p,q))
   else:jm(b,l,q,s,pa+(l,),ca+((m,v),),o)
   b[m]=v;b[i]=p;b[l]=0
 if not f and ca:o.append((pa,ca,p,p))
def gen(b,s):
 o=[];q=[]
 for i,p in enumerate(b):
  if p and (p>0)==(s>0):
   jm(b,i,p,s,(i,),(),o)
   for d in range(4):
    if abs(p)<2 and d//2==(s>0):continue
    t=NB[i][d]
    if t>=0 and b[t]==0:
     k=2 if p==1 and t//4==7 else -2 if p==-1 and t//4==0 else p
     q.append(((i,t),(),p,k))
 return o or q
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p>0:v=(100+MT[i]) if p==1 else 200+KT[i]
   else:v=(100+MT[31-i]) if p==-1 else 200+KT[31-i]
   t+=v if p>0 else -v
 if t:t+=t*(24-n)//64
 return t*s
def sq(i):return F[(i%4)*2+(i//4&1)]+str(i//4+1)
def neg(b,s,d,a,be,pl,nc,q):
 N[0]+=1
 if N[0]>LIM:raise X
 if nc>=40:return 0
 k=(tuple(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=gen(b,s)
 if not ms:return -9999+pl
 if d<=0:
  if not ms[0][1] or q<=0:return ev(b,s)+3*(len(ms)-7)
  ms=[m for m in ms if m[1]];d=0
 bm=e[3] if e else None
 ms.sort(key=lambda m:(-len(m[1]),m[2]==m[3],-(m[0][0]*32+m[0][-1] in K[pl]),-H[m[0][0]*32+m[0][-1]]))
 if bm:
  try:ms.remove(bm);ms.insert(0,bm)
  except ValueError:pass
 bs=-10**9;bi=ms[0];al=a;cut=0
 for j,m in enumerate(ms):
  b[m[0][0]]=0
  for c,v in m[1]:b[c]=0
  b[m[0][-1]]=m[3]
  w=(-al-1,-al) if j else (-be,-al)
  v=-neg(b,-s,d-1 if d>0 else 0,w[0],w[1],pl+1,0 if m[1] else nc+1,q-1 if d<=0 else q)
  if j and al<v<be:v=-neg(b,-s,d-1 if d>0 else 0,-be,-al,pl+1,0 if m[1] else nc+1,q-1 if d<=0 else q)
  b[m[0][-1]]=0;b[m[0][0]]=m[2]
  for c,w in m[1]:b[c]=w
  if v>bs:bs=v;bi=m
  if bs>al:al=bs
  if al>=be:
   cut=1
   if not m[1]:
    z=m[0][0]*32+m[0][-1];H[z]+=1<<d
    if K[pl][0]!=z:K[pl][1]=K[pl][0];K[pl][0]=z
   break
 if len(T)>200000:T.clear()
 T[k]=(d,1 if cut else 0 if bs>a else 2,bs,bi)
 return bs
def choose(pos,legal):
 f=pos.split();b=[0]*32
 for i,ch in enumerate(f[0]):b[i]=[0,1,2,-1,-2]["bBwW".find(ch)+1]
 s=1 if f[1]=="b" else -1;nc=int(f[2]);ms=gen(b,s)
 if len(ms)==1:return "".join(map(sq,ms[0][0]))
 N[0]=0;bt=ms[0]
 for d in range(1,15):
  try:
   al=-10**9
   for m in ms:
    b[m[0][0]]=0
    for c,v in m[1]:b[c]=0
    b[m[0][-1]]=m[3]
    v=-neg(b,-s,d-1,-10**9,-al,1,0 if m[1] else nc+1,20)
    b[m[0][-1]]=0;b[m[0][0]]=m[2]
    for c,w in m[1]:b[c]=w
    if v>al:al=v;bt=m
   ms.remove(bt);ms.insert(0,bt)
  except X:break
 mv="".join(map(sq,bt[0]))
 return mv if mv in legal else legal[0]
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
  print("game "+str(g["game"])+": "+g["outcome"]+" by "+g["reason"],file=sys.stderr)
 print("done: "+str(g.get("wins"))+" won, "+str(g.get("draws"))+" drawn, "+str(g.get("losses"))+" lost",file=sys.stderr)
