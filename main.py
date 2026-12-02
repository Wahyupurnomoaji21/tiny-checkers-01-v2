import os,json,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL","")
LIM=20000
N=0
TT={}
K=[[None]*2 for _ in range(64)]
H=[[0]*32 for _ in range(32)]
BM=None
class T(Exception):pass
D=((1,-1),(1,1),(-1,-1),(-1,1))
NM="abcdefgh"
SQ=[(i//4,(i%4)*2+(i//4&1)) for i in range(32)]
SN=[NM[f]+str(r+1) for r,f in SQ]
AJ=[[-1]*4 for _ in range(32)]
LD=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,f=SQ[i]
 for k in range(4):
  dr,df=D[k];a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:AJ[i][k]=a*4+(b-(a&1))//2
  c,d=r+2*dr,f+2*df
  if 0<=c<8 and 0<=d<8:LD[i][k]=c*4+(d-(c&1))//2
PM=[100+5*r+4*(2<=f<=5)+8*(r==0)-3*(f==0 or f==7) for r,f in SQ]
PK=[200+12-(abs(2*r-7)+abs(2*f-7))//2 for r,f in SQ]
def jp(b,w,c,pt,cs,pc,out):
 go=False
 for k in range(4):
  if abs(pc)==1 and (k<2)!=(w>0):continue
  a=AJ[c][k];l=LD[c][k]
  if a<0 or l<0 or b[l] or b[a]*w>=0:continue
  go=True;v=b[a];b[a]=0;b[c]=0
  if (w>0 and SQ[l][0]==7) or (w<0 and SQ[l][0]==0):out.append((pt+(l,),cs+((a,v),),pc,2*w))
  else:b[l]=pc;jp(b,w,l,pt+(l,),cs+((a,v),),pc,out);b[l]=0
  b[a]=v;b[c]=pc
 if not go and cs:out.append((pt,cs,pc,pc))
def gen(b,w):
 out=[]
 for i,p in enumerate(b):
  if p*w>0:jp(b,w,i,(i,),(),p,out)
 if out:return out
 for i,p in enumerate(b):
  if p*w>0:
   for k in range(4):
    if abs(p)==1 and (k<2)!=(w>0):continue
    a=AJ[i][k]
    if a>=0 and not b[a]:out.append(((i,a),(),p,2*w if (w>0 and SQ[a][0]==7) or (w<0 and SQ[a][0]==0) else p))
 return out
def ev(b,w,mv):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;j=i if p>0 else 31-i;v=PM[j] if abs(p)==1 else PK[j];t+=v if p>0 else -v
 t+=t*(24-n)//64
 s=w*t
 if not any(m[1] for m in mv):s+=3*(len(mv)-7)
 return s
def ap(b,m):
 b[m[0][0]]=0
 for c,v in m[1]:b[c]=0
 b[m[0][-1]]=m[3]
def un(b,m):
 b[m[0][-1]]=0
 for c,v in m[1]:b[c]=v
 b[m[0][0]]=m[2]
def qs(b,w,al,be,q,pl,qu):
 global N
 N+=1
 if N>LIM:raise T
 if qu>=40:return 0
 mv=gen(b,w)
 if not mv:return -9999+pl
 s=ev(b,w,mv)
 if s>=be:return s
 if s>al:al=s
 if q<=0:return al
 cp=[m for m in mv if m[1]]
 if not cp:return al
 cp.sort(key=lambda m:sum(abs(v) for _,v in m[1]),reverse=True)
 for m in cp:
  ap(b,m);t=-qs(b,-w,-be,-al,q-1,pl+1,0);un(b,m)
  if t>=be:return t
  if t>al:al=t
 return al
def sr(b,w,d,al,be,pl,qu):
 global N,BM
 N+=1
 if N>LIM:raise T
 if qu>=40:return 0
 mv=gen(b,w)
 if not mv:return -9999+pl
 if d<=0:return qs(b,w,al,be,20,pl,qu)
 ky=(tuple(b),w);e=TT.get(ky)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=al:return e[1]
 mv.sort(key=lambda m:(sum(abs(v) for _,v in m[1]),m[0] in K[pl],H[m[0][0]][m[0][-1]]),reverse=True)
 if e and e[3]:
  for m in mv:
   if m[0]==e[3]:mv.remove(m);mv.insert(0,m);break
 bs=-99999;bm=None;fl=2
 for x,m in enumerate(mv):
  ap(b,m);nq=0 if m[1] else qu+1
  if x==0:s=-sr(b,-w,d-1,-be,-al,pl+1,nq)
  else:
   s=-sr(b,-w,d-1,-al-1,-al,pl+1,nq)
   if al<s<be:s=-sr(b,-w,d-1,-be,-al,pl+1,nq)
  un(b,m)
  if s>bs:bs=s;bm=m
  if pl==0:BM=bm
  if s>=be:
   if not m[1]:
    K[pl][1]=K[pl][0];K[pl][0]=m[0];a0,a1=m[0][0],m[0][-1];H[a0][a1]+=d*d
    if H[a0][a1]>1024:
     for r in H:
      for j in range(32):r[j]//=2
   TT[ky]=(d,s,1,m[0]);return s
  if s>al:al=s;fl=0
 TT[ky]=(d,bs,fl,bm[0]);return bs
def choose(ps,legal):
 global N,BM
 pt=ps.split();b=[0]*32
 for i,ch in enumerate(pt[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 w=1 if pt[1]=="b" else -1;qu=int(pt[2])
 mv=gen(b,w)
 if len(mv)<2:return "".join(SN[i] for i in mv[0][0]) if mv else legal[0]
 N=0;best=mv[0];BM=best
 for d in range(1,15):
  try:sr(b,w,d,-99999,99999,0,qu)
  except T:break
  best=BM
  if N>LIM:break
 s="".join(SN[i] for i in best[0])
 return s if s in legal else legal[0]
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
def main():
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  if g["status"]=="your_move":post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
if __name__=="__main__":main()
