import os,json,urllib.request as U
R=range;SQ=[(f,r)for r in R(8)for f in R(8)if(f+r)%2<1];IX={s:i for i,s in enumerate(SQ)}
D=(1,1),(-1,1),(1,-1),(-1,-1);NB=[[IX.get((f+a,r+b),-1)for a,b in D]for f,r in SQ]
JP=[[(n,NB[n][d])if n>=0 and NB[n][d]>=0 else 0 for d,n in enumerate(x)]for x in NB]
DD=(2,3),(0,1),R(4)
PW=[(7-r)*11+9-abs(2*f-7)//2*3+(r>6)*8+(3-r)*16*(r<3)for f,r in SQ];PB=[PW[IX[7-f,7-r]]for f,r in SQ]
TT={};ND=0;BUD=15000;KL=[[0,0]for _ in R(64)]
class Ab(Exception):pass
def B(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def G(wm,wk,bm,bk,sd,co=0):
 ow,fo,km=(wm|wk,bm|bk,wk)if sd<1 else(bm|bk,wm|wk,bk);kr=7*sd;mv=[];qm=[];oc=ow|fo
 for s in B(ow):
  kg=km>>s&1;ds=DD[2 if kg else sd];sb=~(1<<s);st=[(s,fo,0,(s,))]
  for d in ds:
   t=NB[s][d]
   if t>=0 and not oc>>t&1:qm.append((s,t,0,not kg and SQ[t][1]==kr,(s,t)))
  while st:
   c,fr,cap,p=st.pop();fd=0
   for d in ds:
    j=JP[c][d]
    if j and fr>>j[0]&1 and not((ow&sb)|fr)>>j[1]&1:
     fd=1;nc=cap|1<<j[0]
     if not kg and SQ[j[1]][1]==kr:mv.append((s,j[1],nc,1,p+(j[1],)))
     else:st.append((j[1],fr&~(1<<j[0]),nc,p+(j[1],)))
   if cap and not fd:mv.append((s,c,cap,0,p))
 return mv if mv or co else qm
def A(wm,wk,bm,bk,sd,m):
 b=[wm,wk,bm,bk];s,t,c,p,_=m;i=2*sd;b[i+(b[i+1]>>s&1 or p)]|=1<<t;u=~(1<<s);b[i]&=u;b[i+1]&=u;b[2-i]&=~c;b[3-i]&=~c;return b
T8=lambda T:[[sum(T[c*8+i]for i in R(8)if v>>i&1)for v in R(256)]for c in R(4)]
WP,BP,KP=T8([100+v for v in PW]),T8([100+v for v in PB]),T8([310+14-abs(2*f-7)-abs(2*r-7)for f,r in SQ])
NM=[[sum(1<<NB[s][d]for d in DD[k]if NB[s][d]>=0)for s in R(32)]for k in R(3)]
PS=lambda T,m:sum(T[c][m>>8*c&255]for c in R(4))
def E(wm,wk,bm,bk,sd):
 oc=wm|wk|bm|bk;mw=(wm|wk).bit_count();mb=(bm|bk).bit_count();ph=mw+mb
 sc=PS(WP,wm)-PS(BP,bm)+PS(KP,wk)-PS(KP,bk)+(mw-mb)*(24-ph)*2
 for m,nm,w in((wm,0,3),(bm,1,-3),(wk,2,2),(bk,2,-2)):
  x=m
  while x:b=x&-x;sc+=w*(NM[nm][b.bit_length()-1]&~oc).bit_count();x^=b
 return sc if sd<1 else-sc
def S(wm,wk,bm,bk,sd,dp,a,b,py):
 global ND;ND+=1
 if ND>BUD:raise Ab
 if dp<=0:
  mv=G(wm,wk,bm,bk,sd)
  if not mv:return-1e5+py
  if not mv[0][2]:return E(wm,wk,bm,bk,sd)
  bst=-1e9
  for m in mv:
   v=-S(*A(wm,wk,bm,bk,sd,m),1-sd,-1,-b,-a,py+1)
   if v>bst:bst=v
   a=max(a,v)
   if a>=b:return bst
  return bst
 e=TT.get((wm,wk,bm,bk,sd));tm=e[3]if e else 0;a0=a
 if py and e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:b=min(b,e[1])
  if a>=b:return e[1]
 mv=G(wm,wk,bm,bk,sd)
 if not mv:return-1e5+py
 bst=-1e9;bmv=mv[0];i=0
 fk=(bk,wk)[sd];k1=KL[py&63][0];mv.sort(key=lambda m:(m==tm)*1e5+(m[2]>0)*1e4+m[2].bit_count()*100+(m[2]&fk).bit_count()*210+m[3]*500+(m==k1)*3000)
 for m in mv:
  i+=1;st=A(wm,wk,bm,bk,sd,m);rd=dp-1+(m[2]>0)
  if i==1:v=-S(*st,1-sd,rd,-b,-a,py+1)
  else:
   v=-S(*st,1-sd,rd,-a-1,-a,py+1)
   if a<v<b:v=-S(*st,1-sd,rd,-b,-a,py+1)
  if v>bst:bst,bmv=v,m
  a=max(a,v)
  if a>=b:
   if not m[2]:
    k=KL[py&63]
    if k[0]!=m:k[1],k[0]=k[0],m
   break
 TT[wm,wk,bm,bk,sd]=(dp,bst,0 if a0<bst<b else 1+(bst<b),bmv);return bst
def M(m):return"".join(chr(97+SQ[s][0])+str(SQ[s][1]+1)for s in m[4])
def C(wm,wk,bm,bk,sd,lg=None):
 global ND
 mv=G(wm,wk,bm,bk,sd)
 if lg:mv=[m for m in mv if M(m)in lg]or mv
 if len(mv)<2:return mv[0]if mv else None
 TT.clear();ND=0;bst=mv[0]
 for dp in R(1,50):
  try:S(wm,wk,bm,bk,sd,dp,-1e9,1e9,0)
  except Ab:break
  bst=TT[wm,wk,bm,bk,sd][3]
 return bst
def H(u,d):
 with U.urlopen(U.Request(u,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=9)as x:return json.loads(x.read())
def main():
 BS=os.getenv('MAKEFUN_ENV_URL','').rstrip('/')
 if not BS:
  st=[4095<<20,0,4095,0];sd=1
  for _ in R(6):m=C(*st,sd);print(M(m));st=A(*st,sd,m);sd=1-sd
  print('OK');return
 while 1:
  g=H(BS+'/game',{})
  if g['status']=='done':break
  while g['status'][0]=='y':
   p=g['position'].split();b=[0]*4
   for i,ch in enumerate(p[0]):j='wWbB'.find(ch);b[j]|=(j>=0)<<i
   L=g['legal_moves'];mv=M(C(*b,p[1]=='b',L));mv=mv if mv in L else L[0]
   g=H(BS+'/move',{'game':g['game'],'move':mv})
if __name__=='__main__':main()