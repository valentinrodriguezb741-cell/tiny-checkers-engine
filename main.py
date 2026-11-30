import json,os,sys,urllib.request as U,urllib.error as E
V=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+R[i]%2 for i in range(32)]
def I(r,c):
 return r*4+c//2 if 0<=r<8 and 0<=c<8 and (r+c)%2==0 else -1
S=[];J=[]
for i in range(32):
 s=[];j=[]
 for d,e in((-1,-1),(-1,1),(1,-1),(1,1)):
  t=I(R[i]+d,C[i]+e)
  if t>=0:s.append((t,d))
  m=I(R[i]+d,C[i]+e);l=I(R[i]+2*d,C[i]+2*e)
  if m>=0 and l>=0:j.append((m,l,d))
 S.append(s);J.append(j)
A=[0,0,2,4,7,11,16,0]
P=[];M=[]
for i in range(32):
 v=A[R[i]]+(3 if 2<=R[i]<=5 and 2<=C[i]<=5 else 0)-(1 if C[i] in(0,7) else 0)+(8 if R[i]==0 and C[i] in(2,6) else 4 if R[i]==0 and C[i]==4 else 0);P.append(v);M.append(3*min(C[i],7-C[i])+min(R[i],7-R[i])-6)
T={};N=[0];B=20000;A=[0]
def G(b,s):
 o=[]
 for q,p in enumerate(b):
  if p and(p>0)==(s==1):K(b,q,p,s,[q],o)
 if o:return o
 m=[]
 for q,p in enumerate(b):
  if p and(p>0)==(s==1):
   k=abs(p)==2
   for t,d in S[q]:
    if(k or(s==1 and d==1)or(s==-1 and d==-1))and b[t]==0:m.append((q,t))
 return m
def K(b,q,p,s,h,o):
 f=0;k=abs(p)==2
 for m,l,d in J[q]:
  if(k or(s==1 and d==1)or(s==-1 and d==-1))and b[m] and b[m]*s<0 and b[l]==0:
   f=1;c=b[m];b[q]=0;b[m]=0;b[l]=p;h.append(l)
   w=not k and((s==1 and R[l]==7)or(s==-1 and R[l]==0))
   if w:b[l]=p*2;o.append(tuple(h))
   else:K(b,l,p,s,h,o)
   h.pop();b[l]=0;b[m]=c;b[q]=p
 if not f and len(h)>1:o.append(tuple(h))
def Y(b,h):
 n=b[:];p=n[h[0]];n[h[0]]=0;c=0
 for a,d in zip(h,h[1:]):
  if R[a]-R[d] in(2,-2):
   m=I((R[a]+R[d])//2,(C[a]+C[d])//2)
   if n[m]:n[m]=0;c+=1
 n[h[-1]]=p
 if abs(p)==1:
  if p==1 and R[h[-1]]==7:n[h[-1]]=2
  if p==-1 and R[h[-1]]==0:n[h[-1]]=-2
 return n,c
def Vv(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+P[i]
  elif p==2:s+=130+M[i]
  elif p==-1:s-=100+P[31-i]
  elif p==-2:s-=130+M[31-i]
 return s
def Q(b,s,a,z,y):
 N[0]+=1
 if N[0]>B:A[0]=1;return 0
 if not G(b,s):return -10000+y
 v=s*Vv(b)
 if v>=z:return z
 a=max(a,v)
 m=G(b,s);c=[x for x in m if R[x[0]]-R[x[1]] in(2,-2)]
 if not c:return a
 for h in c:
  if y>12:break
  n,_=Y(b,h);v=-Q(n,-s,-z,-a,y+1)
  if v>a:a=v
  if a>=z:break
 return a
def X(b,s,d,a,z,y):
 N[0]+=1
 if N[0]>B:A[0]=1;return 0
 k=(tuple(b),s,d)
 if k in T:
  v,f=T[k]
  if f==0 or(f==1 and v>=z)or(f==-1 and v<=a):return v
 m=G(b,s)
 if not m:return -10000+y
 if d<=0:return Q(b,s,a,z,y)
 o=a
 m.sort(key=lambda h:-Y(b,h)[1])
 r=-10**9
 for h in m:
  n,_=Y(b,h);v=-X(n,-s,d-1,-z,-a,y+1)
  if A[0]:return 0
  r=max(r,v);a=max(a,v)
  if a>=z:break
 T[k]=(r,0 if r>o and r<z else 1 if r>=z else -1);return r
def D(b,s,L):
 if len(L)<2:return L[0]
 best=L[0];N[0]=0
 L.sort(key=lambda h:(-Y(b,h)[1],not(abs(b[h[0]])==1 and((s==1 and R[h[-1]]==7)or(s==-1 and R[h[-1]]==0)))))
 for d in(2,4,6,8,10):
  A[0]=0;cb=None;cs=-10**9;a=-10**9
  for h in L:
   n,_=Y(b,h);v=-X(n,-s,d-1,-10**9,-a,1)
   if A[0]:break
   if v>cs:cs,cb=v,h
   a=max(a,v)
  if not A[0] and cb:
   best=cb;L.remove(best);L.insert(0,best)
  if A[0] or cs>9000:break
 return best
def O(p):
 b={}
 for i,ch in enumerate(p.split()[0]):
  b[F[C[i]]+str(R[i]+1)]=ch
 return b
def Z(t):
 return [t[i:i+2] for i in range(0,len(t),2)]
def H(p,x):
 q=U.Request(V+p,data=json.dumps(x).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q) as r:return json.load(r)
 except E.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
def W(p):
 b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in p.split()[0]]
 return b
while 1:
 g=H("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bd=O(g["position"]);s=1 if g["position"].split()[1]=="b" else -1
  L=[]
  for t in g["legal_moves"]:
   q=Z(t);L.append(tuple(I(int(x[1])-1,F.index(x[0]))for x in q))
  g=H("/move",{"game":g["game"],"move":"".join(F[C[x]]+str(R[x]+1)for x in D(W(g["position"]),s,L))})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
