import os,json,urllib.request as U
R=range;SQ=[(f,r)for r in R(8)for f in R(8)if(f+r)%2<1];IX={s:i for i,s in enumerate(SQ)}
D=(1,1),(-1,1),(1,-1),(-1,-1);NB=[[IX.get((f+a,r+b),-1)for a,b in D]for f,r in SQ];DD=(2,3),(0,1),(0,1,2,3)
PW=[(7-r)*11+9-abs(2*f-7)//2*3+(r>6)*8+(3-r)*16*(r<3) for f,r in SQ];PB=[PW[IX[7-f,7-r]]for f,r in SQ]
INF=10**9;TT={};ND=0;BUD=9000
class Ab(Exception):pass
def B(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def G(wm,wk,bm,bk,sd,co=0):
 ow,fo,km=(wm|wk,bm|bk,wk)if sd<1 else(bm|bk,wm|wk,bk);kr=7*sd;mv=[]
 for s in B(ow):
  kg=km>>s&1
  def F(c,fr,cap,p):
   fd=0
   for d in DD[2 if kg else sd]:
    mi=NB[c][d];la=NB[mi][d]if mi>=0 else-1
    if la>=0 and fr>>mi&1 and(la==s or not(ow|fr)>>la&1):
     fd=1;nc=cap|1<<mi
     if not kg and SQ[la][1]==kr:mv.append((s,la,nc,1,p+(la,)))
     else:F(la,fr&~(1<<mi),nc,p+(la,))
   if cap and not fd:mv.append((s,c,cap,0,p))
  F(s,fo,0,(s,))
 if mv or co:return mv
 for s in B(ow):
  for d in DD[2 if km>>s&1 else sd]:
   t=NB[s][d]
   if t>=0 and not(ow|fo)>>t&1:mv.append((s,t,0,not km>>s&1 and SQ[t][1]==kr,(s,t)))
 return mv
def A(wm,wk,bm,bk,sd,m):
 b=[wm,wk,bm,bk];s,t,c,p,_=m;i=2*sd;b[i+(b[i+1]>>s&1 or p)]|=1<<t;u=~(1<<s);b[i]&=u;b[i+1]&=u;b[2-i]&=~c;b[3-i]&=~c;return b
def E(wm,wk,bm,bk,sd):
 oc=wm|wk|bm|bk;sc=sum(100+PW[s]for s in B(wm))-sum(100+PB[s]for s in B(bm))+310*(wk.bit_count()-bk.bit_count())+3*sum(q for q,ow in((1,wm),(-1,bm))for s in B(ow)for d in DD[q<0]if NB[s][d]>=0 and not oc>>NB[s][d]&1)
 mw=(wm|wk).bit_count();mb=(bm|bk).bit_count();sc+=(mw-mb)*(24-mw-mb)*2
 return sc if sd<1 else-sc
def O(mv,sd,wk,bk,tm):
 fk=(bk,wk)[sd];return sorted(mv,key=lambda m:(m==tm)*100000+(m[2]>0)*10000+m[2].bit_count()*100+(m[2]&fk).bit_count()*210+m[3]*500,reverse=1)
def S(wm,wk,bm,bk,sd,dp,a,b,py):
 global ND;ND+=1
 if ND>BUD:raise Ab
 if dp<=0:
  a=max(a,E(wm,wk,bm,bk,sd))
  if a>=b:return a
  for m in G(wm,wk,bm,bk,sd,1):
   v=-S(*A(wm,wk,bm,bk,sd,m),1-sd,-1,-b,-a,py+1)
   if v>=b:return v
   a=max(a,v)
  return a
 key=(wm,wk,bm,bk,sd);e=TT.get(key);tm=e and e[2];a0=a
 if e and e[0]>=dp:return e[1]
 mv=G(wm,wk,bm,bk,sd)
 if not mv:return-100000+py
 bst=-INF
 for m in O(mv,sd,wk,bk,tm):
  v=-S(*A(wm,wk,bm,bk,sd,m),1-sd,dp-1,-b,-a,py+1)
  if v>bst:bst,bmv=v,m
  a=max(a,v)
  if a>=b:break
 TT[key]=(dp,bst,bmv)if a0<bst<b else(0,0,bmv);return bst
def M(m):return"".join(chr(97+SQ[s][0])+str(SQ[s][1]+1)for s in m[4])
def C(wm,wk,bm,bk,sd,lg=None):
 global ND
 mv=G(wm,wk,bm,bk,sd)
 if lg:mv=[m for m in mv if M(m)in lg]or mv
 if len(mv)<2:return mv[0]if mv else None
 TT.clear();ND=0;bst=mv[0]
 for dp in R(1,15):
  try:S(wm,wk,bm,bk,sd,dp,-INF,INF,0)
  except Ab:break
  bst=TT[(wm,wk,bm,bk,sd)][2]
 return bst
PM={'w':0,'W':1,'b':2,'B':3}
def H(u,d):
 with U.urlopen(U.Request(u,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=9)as x:return json.loads(x.read())
def main():
 BS=os.getenv('MAKEFUN_ENV_URL','').rstrip('/')
 if not BS:
  st=[4095<<20,0,4095,0];sd=1
  for _ in R(6):
   m=C(*st,sd)
   if not m:break
   print(M(m));st=A(*st,sd,m);sd=1-sd
  print('OK');return
 while 1:
  g=H(BS+'/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   p=g['position'].split();b=[0]*4
   for i,ch in enumerate(p[0]):
    if ch in PM:b[PM[ch]]|=1<<i
   mv=M(C(*b,p[1]=='b',g['legal_moves']))
   if mv not in g['legal_moves']:mv=g['legal_moves'][0]
   g=H(BS+'/move',{'game':g['game'],'move':mv})
if __name__=='__main__':main()
