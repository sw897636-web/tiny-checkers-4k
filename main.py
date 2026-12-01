import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q)as s:return json.load(s)
F="abcdefgh"
N=[];Q=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;Q.append(F[f]+str(r+1))
 N.append([y*4+(x-y%2)//2 if 0<=y<8 and 0<=x<8 and x%2==y%2 else -1 for y,x in((r+1,f-1),(r+1,f+1),(r-1,f-1),(r-1,f+1))])
M={".":0,"b":1,"B":2,"w":3,"W":4}
def D(p):return((0,1),(2,3))[(p-1)//2]if p%2 else(0,1,2,3)
def J(b,i,p,t,o):
 m=0
 for d in D(p):
  j=N[i][d]
  if j<0:continue
  k=N[j][d];q=b[j]
  if k>=0 and q and q//3!=p//3 and b[k]==0:
   m=1;b[j]=0;b[i]=0;b[k]=p
   if p%2 and(k//4==7 if p<3 else k//4==0):o.append(t+[k])
   else:J(b,k,p,t+[k],o)
   b[j]=q;b[i]=p;b[k]=0
 if not m and len(t)>1:o.append(t)
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and p//3==s:J(b,i,p,[i],o)
 if o:return[("".join(Q[x]for x in t),t)for t in o]
 o=[]
 for i,p in enumerate(b):
  if p and p//3==s:
   for d in D(p):
    j=N[i][d]
    if j>=0 and b[j]==0:o.append((Q[i]+Q[j],[i,j]))
 return o
def A(b,t):
 c=b[:];p=c[t[0]];c[t[0]]=0
 for a,z in zip(t,t[1:]):
  if abs(a-z)>5:c[(a+z+(a//4&1))//2]=0
 q=t[-1];c[q]=p+(p%2 and(q//4==7 if p<3 else q//4==0))
 return c
def E(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=(i%4)*2+r%2;v=100+6*r+2*(7-abs(2*f-7))if p==1 else 100+6*(7-r)+2*(7-abs(2*f-7))if p==3 else 150+3*(7-abs(2*f-7))
   t+=v if p<3 else-v
 return t*(56-n)//32
T={};H=[[0]*32 for _ in range(32)];ND=0;LIM=8000
class X(Exception):pass
def S(b,s,d,a,be,pl):
 global ND;ND+=1
 if ND>LIM:raise X
 k=(bytes(b),s);e=T.get(k);bm=None
 if e and e[0]>=d:
  bm=e[3]
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  elif e[2]==2:be=min(be,e[1])
  if a>=be:return e[1]
 ms=G(b,s)
 if not ms:return-9999+pl
 cp=abs(ms[0][1][0]-ms[0][1][1])>5
 if d<=0 and not cp:
  v=E(b)
  return v if s==0 else-v
 a0=a;bv=-10**9;bb=None
 ms.sort(key=lambda m:(m[1]!=bm,-(len(m[1])-1)if abs(m[1][0]-m[1][1])>5 else 0,-H[m[1][0]][m[1][-1]]))
 for mv,t in ms:
  v=-S(A(b,t),1-s,d-1 if d>0 else 0,-be,-a,pl+1)
  if v>bv:bv=v;bb=t
  if v>a:a=v
  if a>=be:
   H[t[0]][t[-1]]+=d*d+1
   break
 T[k]=(d,bv,0 if bv>a0 and bv<be else 1 if bv>=be else 2,bb)
 return bv
def R(b,s):
 global ND
 ms=G(b,s)
 if len(ms)==1:return ms[0][0]
 ND=0;bm=ms[0][0]
 if len(T)>150000:T.clear()
 for d in range(2,14):
  try:
   sc=-10**9;bd=bm
   for mv,t in ms:
    v=-S(A(b,t),1-s,d-1,-10**9,10**9,1)
    if v>sc:sc=v;bd=mv
   bm=bd
  except X:break
 return bm
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 if g.get("status") not in("your_move","over"):break
 while g.get("status")=="your_move":
  f=g["position"].split();b=[M[c]for c in f[0]];s=0 if f[1]=="b" else 1
  m=R(b,s);li=g["legal_moves"]
  if m not in li:m=li[0]
  for x in[m]+[y for y in li if y!=m]:
   try:g=P("/move",{"game":g["game"],"move":x});break
   except Exception:continue
  else:
   try:g=P("/resign",{"game":g["game"]})
   except Exception:break
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
