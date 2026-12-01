import json,os
from urllib.request import urlopen,Request
U=os.environ['MAKEFUN_ENV_URL']
R=(1,1,-1,-1);F=(-1,1,-1,1)
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  a=r+R[d];c=f+F[d]
  if 0<=a<8 and 0<=c<8:S[q*4+d]=a*4+c//2
  a=r+2*R[d];c=f+2*F[d]
  if 0<=a<8 and 0<=c<8:J[q*4+d]=a*4+c//2
M=[0]*32;Q=[0]*32
for q in range(32):
 r=q//4;f=q%4*2+r%2
 M[q]=r*6+int(3-abs(f-3.5))*3+(10 if r==0 else 4 if r==1 else 0)
 Q[q]=int(7-(abs(f-3.5)+abs(r-3.5)))*4
N=[0];T={};L={};H={}
class A(Exception):pass
def c(b,q,p,s,a,y,v,o):
 f=False
 for d in((0,1)if p==1 else(2,3)if p==3 else(0,1,2,3)):
  m=S[q*4+d];j=J[q*4+d]
  if m<0 or j<0:continue
  w=b[m]
  if w==0 or(w<3)==(s>0)or b[j]:continue
  f=True;b[m]=0;b[q]=0
  k=(p==1 and j>=28)or(p==3 and j<4)
  n=(2 if p==1 else 4)if k else p
  b[j]=n
  u=v+(100 if w in(1,3)else 150)
  if k:o.append((a+(j,),y+(m,),p,n,u+30))
  else:c(b,j,n,s,a+(j,),y+(m,),u,o)
  b[j]=0;b[m]=w;b[q]=p
 if not f and y:o.append((a,y,p,p,v))
def g(b,s):
 o=[]
 for q in range(32):
  p=b[q]
  if p and(p<3)==(s>0):c(b,q,p,s,(q,),(),0,o)
 if o:return o
 for q in range(32):
  p=b[q]
  if p and(p<3)==(s>0):
   for d in((0,1)if p==1 else(2,3)if p==3 else(0,1,2,3)):
    t=S[q*4+d]
    if t>=0 and b[t]==0:
     n=(2 if p==1 else 4)if(p==1 and t>=28)or(p==3 and t<4)else p
     o.append(((q,t),(),p,n,30 if n!=p else 0))
 return o
def e(b,nc):
 s=n=0
 for q,p in enumerate(b):
  if p==1:s+=100+M[q];n+=1
  elif p==2:s+=150+Q[q];n+=1
  elif p==3:s-=100+M[31-q];n+=1
  elif p==4:s-=150+Q[q];n+=1
 s=s*(100+(24-n)*2)//100
 if nc>=15 and s:s-=(1 if s>0 else-1)*(nc-15)*4
 return s
def d(b,m):
 n=b[:];a,y,p,w,v=m
 n[a[0]]=0
 for t in y:n[t]=0
 n[a[-1]]=w
 return n
def f(b,s,D,a,be,p,nc):
 N[0]+=1
 if N[0]>=20000:raise A()
 ms=g(b,s)
 if not ms:return-100000+p
 if D<=0 and not ms[0][1]:return e(b,nc)*s
 k=(bytes(b),s);v=T.get(k)
 if v and v[0]>=D:
  if v[2]==0:return v[1]
  if v[2]==1 and v[1]>a:a=v[1]
  elif v[2]==2 and v[1]<be:be=v[1]
  if a>=be:return v[1]
 kl=L.get(p,())
 ms.sort(key=lambda m:-(m[4]+(500 if m[0] in kl else 0)+H.get(m[0],0)))
 if v:
  for i,m in enumerate(ms):
   if m[0]==v[3]:ms.insert(0,ms.pop(i));break
 bs=-1000000;bm=ms[0][0];a0=a
 for m in ms:
  w=-f(d(b,m),-s,D-1,-be,-a,p+1,0 if m[1]else nc+1)
  if w>bs:bs=w;bm=m[0]
  if w>a:a=w
  if a>=be:
   if not m[1]:
    k2=L.get(p,())
    if m[0] not in k2:L[p]=(m[0],)+k2[:1]
    H[m[0]]=H.get(m[0],0)+D*D
   break
 T[k]=(D,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def x(n):
 f=ord(n[0])-97;r=ord(n[1])-49
 return r*4+f//2
def y(q):
 r=q//4
 return 'abcdefgh'[q%4*2+r%2]+str(r+1)
def z(a,c):
 r=(a//4+c//4)//2;f=((a%4)*2+(a//4)%2+(c%4)*2+(c//4)%2)//2
 return r*4+f//2
def h(b,s,l,nc):
 o=[]
 for t in l:
  a=tuple(x(t[i:i+2])for i in range(0,len(t),2))
  y=[]
  for q,w in zip(a,a[1:]):
   if abs(q//4-w//4)==2:y.append(z(q,w))
  p=b[a[0]];n=(2 if p==1 else 4)if(p==1 and a[-1]>=28)or(p==3 and a[-1]<4)else p
  o.append((a,tuple(y),p,n,0))
 if len(o)==1:return o[0]
 N[0]=0;T.clear();L.clear();H.clear()
 bs=o[0];bv=-1000000
 o.sort(key=lambda m:-(len(m[1])*100+(30 if m[3]!=m[2]else 0)))
 for D in range(2,41,2):
  try:
   a=-1000000;be=1000000;w2=-1000000;bm=bs
   for m in o:
    v=-f(d(b,m),-s,D-1,-be,-a,1,nc)
    if v>w2:w2=v;bm=m
    if v>a:a=v
   bv=w2;bs=bm;o.remove(bm);o.insert(0,bm)
   if abs(bv)>90000:break
  except A:break
 return bs
def p(a,bo):
 r=Request(U+a,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 with urlopen(r)as w:return json.load(w)
while 1:
 G=p('/game',{})
 if G['status']=='done':break
 while G['status']=='your_move':
  t=G['position'].split();b=[0]*32
  for i,ch in enumerate(t[0]):
   if ch!='.':b[i]='.bBwW'.index(ch)
  G=p('/move',{'game':G['game'],'move':''.join(y(q)for q in h(b,1 if t[1]=='b'else-1,G['legal_moves'],int(t[2]))[0])})
