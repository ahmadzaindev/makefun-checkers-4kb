import os,json,re,urllib.request as U
R=range;SQ=[(f,r)for r in R(8)for f in R(8)if(f+r)%2<1];IX={s:i for i,s in enumerate(SQ)}
D=(1,1),(-1,1),(1,-1),(-1,-1);NB=[[IX.get((f+a,r+b),-1)for a,b in D]for f,r in SQ];DD=(0,1),(2,3),(0,1,2,3)
PW=[r*11+9-abs(2*f-7)//2*3+(r<1)*8 for f,r in SQ];PB=[PW[IX[7-f,7-r]]for f,r in SQ];OD=sorted(R(32),key=lambda q:SQ[q][0]-8*SQ[q][1])
INF=10**9;TT={};ND=0;BUD=26000
class Ab(Exception):pass
def B(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def G(wm,wk,bm,bk,sd,co=0):
 ow,fo,km=(wm|wk,bm|bk,wk)if sd<1 else(bm|bk,wm|wk,bk);kr=7-7*sd;mv=[]
 for s in B(ow):
  kg=km>>s&1
  def F(c,fr,cap,p):
   fd=0
   for d in R(4):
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
 for dp in R(1,24):
  try:S(wm,wk,bm,bk,sd,dp,-INF,INF,0)
  except Ab:break
  bst=TT[(wm,wk,bm,bk,sd)][2]
 return bst
PM={'w':0,'W':1,'r':0,'R':1,'b':2,'B':3}
def PS(st):
 bd=st.get('board');sd=str(st.get('turn')).lower();sd=1 if'black'in sd or sd in'1b'else 0
 v=st.get('legal_moves');lg=sorted({t for e in v or[]for t in["".join(re.findall(r'[a-h][1-8]',str(e).lower()))]if len(t)>3})or None
 b=[0]*4;t=re.sub(r'[^\w.-]','',str(bd))
 if 32<=len(t)<64:
  for i,ch in enumerate(t[:32]):
   if ch in PM:b[PM[ch]]|=1<<OD[i]
 else:
  for i,ch in enumerate(t[:64]):
   s=IX.get((i%8,7-i//8),-1)
   if s>=0 and ch in PM:b[PM[ch]]|=1<<s
 dn=st.get('done')or st.get('winner')or st.get('status')=='finished'
 return(*b,sd,lg,st.get('game_id'),dn)
def H(u,d=None):
 with U.urlopen(U.Request(u,json.dumps(d).encode()if d else None,{'Content-Type':'application/json'}),timeout=9)as x:
  try:return json.loads(x.read())
  except:return{}
def main():
 BS=os.getenv('MAKEFUN_ENV_URL','').rstrip('/')
 if not BS:
  st=[4095,0,4095<<20,0];sd=0
  for _ in R(6):
   m=C(*st,sd)
   if not m:break
   print(M(m));st=A(*st,sd,m);sd=1-sd
  print('OK');return
 pg=None;gm=0
 while 1:
  try:st=H(BS+'/game')
  except:break
  if not isinstance(st,dict):break
  wm,wk,bm,bk,sd,lg,gid,dn=PS(st)
  if dn and(gm>29 or gid==pg):break
  if dn:gm+=1;pg=gid;continue
  m=C(wm,wk,bm,bk,sd,lg);mv=M(m)if m else None
  if lg and mv not in lg:mv=max(lg,key=len)
  if not mv:break
  try:H(BS+'/move',{'move':mv,'game_id':gid})
  except:break
if __name__=='__main__':main()
