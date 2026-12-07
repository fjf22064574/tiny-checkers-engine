import json as J,os,urllib.request as U
M=100000
F="abcdefgh"
N=[F[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
S=[];P=[]
for _ in range(32):
 r,f=_//4,(_%4)*2+(_//4)%2
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;S.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  x,y=r+2*a,f+2*b;P.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
A=[0,0,2,4,7,11,16,0]
MP=[];KP=[]
for _ in range(32):
 r,f=_//4,(_%4)*2+(_//4)%2;m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6)else(4 if f==4 else 0)
 MP.append(m);KP.append(3*(min(f,7-f)+min(r,7-r))-6)
def D(p,s):return range(4)if abs(p)==2 else(0,1)if s==1 else(2,3)
def j(b,s,q,p,o):
 w=b[q];v=0
 for d in D(w,s):
  m,n=S[q*4+d],P[q*4+d]
  if m>=0 and n>=0 and b[m]*s<0 and b[n]==0:
   v=1;c=b[m];b[q]=0;b[m]=0;b[n]=w
   if abs(w)==1 and(n>=28 if s==1 else n<4):b[n]=2*s;o.append(tuple(p)+(n,));b[n]=0
   else:j(b,s,n,p+(n,),o)
   b[q]=w;b[m]=c;b[n]=0
 if not v and len(p)>1:o.append(tuple(p))
def g(b,s):
 c=[]
 for q in range(32):
  if b[q]*s>0:j(b,s,q,(q,),c)
 if c:return c
 o=[]
 for q in range(32):
  w=b[q]
  if w*s>0:
   for d in D(w,s):
    n=S[q*4+d]
    if n>=0 and b[n]==0:o.append((q,n))
 return o
def m(b,v):
 p=b[v[0]];b[v[0]]=0;t=[]
 for a,c in zip(v,v[1:]):
  if abs(c//4-a//4)==2:
   x,y=a//4,(a%4)*2+(a//4)%2;u,z=c//4,(c%4)*2+(c//4)%2
   k=(x+u)//2*4+((y+z)//2)//2;t.append((k,b[k]));b[k]=0
 l=v[-1];w=abs(p)==1 and(l>=28 if p==1 else l<4);b[l]=2*p if w else p
 return t,w,p
def u(b,v,t,w,p):
 b[v[-1]]=0;b[v[0]]=p
 for k,c in t:b[k]=c
def e(b,s):
 a=z=n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:a+=100;z+=MP[i]
   elif p==2:a+=130;z+=KP[i]
   elif p==-1:a-=100;z-=MP[31-i]
   else:a-=130;z-=KP[31-i]
 t=a*(24-n);t=t//96 if t>=0 else-((-t)//96)
 return(a+z+t)*s
T={};K=[[None,None]for _ in range(64)];H=[0]*2048
def k(v,s,t,y):
 if v==t:return 1<<30
 if len(v)>2 or abs(v[1]//4-v[0]//4)==2:return(1<<29)+len(v)*100
 if v==K[y][0]:return(1<<28)+1
 if v==K[y][1]:return 1<<28
 return H[((s+1)//2)*1024+v[0]*32+v[1]]
def q(b,s,a,c,n,d):
 if n>=40:return 0
 t=e(b,s)
 if t>=c:return c
 if t>a:a=t
 if d<=0:return a
 o=[]
 for x in range(32):
  if b[x]*s>0:j(b,s,x,(x,),o)
 o.sort(key=lambda v:-len(v))
 for v in o:
  w,x,y=m(b,v);z=-q(b,-s,-c,-a,0,d-1);u(b,v,w,x,y)
  if z>a:a=z
  if a>=c:break
 return a
def f(b,s,d,a,c,n,y):
 if n>=40:return 0
 if d==0:return q(b,s,a,c,n,12)
 z=(bytes(x+2 for x in b),s,n);t=T.get(z)
 if t and t[0]>=d:
  v,o=t[1],t[2]
  if o==0:return v
  if o==1 and v>=c:return v
  if o==2 and v<=a:return v
 v=g(b,s)
 if not v:return-M+y
 w=t[3]if t else None
 v.sort(key=lambda r:-k(r,s,w,y))
 B=-M;G=v[0];a0=a
 for r in v:
  w2,x,y2=m(b,r);o=-f(b,-s,d-1,-c,-a,0 if w2 else n+1,y+1);u(b,r,w2,x,y2)
  if o>B:B=o;G=r
  if o>a:a=o
  if a>=c:
   if abs(r[1]//4-r[0]//4)==1:
    if K[y][0]!=r:K[y][1]=K[y][0];K[y][0]=r
    H[((s+1)//2)*1024+r[0]*32+r[1]]+=d*d
   break
 T[z]=(d,B,2 if B<=a0 else(1 if B>=c else 0),G)
 return B
def df(b):
 n=sum(1 for p in b if p)
 return 7 if n>16 else(8 if n>10 else 10)
def ch(b,s,n):
 v=g(b,s)
 if len(v)==1:return v[0]
 T.clear();d=df(b);B=-M;G=v[0];a=-M
 for r in v:
  w,x,y=m(b,r);o=-f(b,-s,d-1,-M,-a,0 if w else n+1,1);u(b,r,w,x,y)
  if o>B:B=o;G=r
  if o>a:a=o
 return G
def ps(p):
 o=p.split();d={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 return[d[c]for c in o[0]],1 if o[1]=='b' else-1,int(o[2])
def ht(p,o):
 r=U.Request(E+p,data=J.dumps(o).encode(),headers={"content-type":"application/json"})
 with U.urlopen(r)as x:return J.load(x)
E=os.environ["MAKEFUN_ENV_URL"]
while 1:
 G=ht("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  b,s,n=ps(G["position"]);v=ch(b,s,n)
  G=ht("/move",{"game":G["game"],"move":''.join(N[x]for x in v)})
