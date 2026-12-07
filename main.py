import os,json,urllib.request as U
R=range;SQ=[(f,r)for r in R(8)for f in R(8)if f+r&1<1]
D=(1,1),(-1,1),(1,-1),(-1,-1);NB=[[(r+b)*4+(f+a)//2 if 0<=f+a<8 and 0<=r+b<8 else-1 for a,b in D]for f,r in SQ]
JP=[[(n,w)if n>=0 and(w:=NB[n][d])>=0 else 0 for d,n in enumerate(x)]for x in NB]
DD=(2,3),(0,1),R(4)
PW=[109+(7-r)*11-abs(2*f-7)//2*3+(r>6)*8+(3-r)*16*(r<3)for f,r in SQ];PB=PW[::-1]
BW=55,38,22,10
TT={};ND=0;B0=6000;HH=[0]*2048;BM=[0,0];I=10**6
ER=252645135;OR=4042322160;E7=235802126;O7=1886417008
class Ab(Exception):pass
def B(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def G(P,Q,X,Y,sd,rt=0,NB=NB,JP=JP):
 ow,fo,km=[(P|Q,X|Y,Q),(X|Y,P|Q,Y)][sd];kr=7*sd;mv=[];qm=[]
 for s in B(ow):
  kg=km>>s&1;ds=DD[2*kg or sd];st=[(s,fo,0,(s,))]
  for d in ds:
   t=NB[s][d]
   if-1<t and(ow|fo)>>t&1<1:qm.append((s,t,0,(t>>2==kr)>kg,rt and(s,t)))
  while st:
   c,fr,cap,p=st.pop();fd=0
   for d in ds:
    j=JP[c][d]
    if j and fr>>j[0]&1 and((ow&~(1<<s))|fr)>>j[1]&1<1:
     fd=1;nc=cap|1<<j[0]
     if(j[1]>>2==kr)>kg:mv.append((s,j[1],nc,1,rt and p+(j[1],)))
     else:st.append((j[1],fr&~(1<<j[0]),nc,rt and p+(j[1],)))
   if cap and not fd:mv.append((s,c,cap,0,rt and p))
 return mv or qm
def A(P,Q,X,Y,sd,m):
 s,t,c,p,_=m;u=~(1<<s);v=1<<t
 if sd<1:g=Q>>s&1 or p;return P&u|v*(not g),Q&u|v*g,X&~c,Y&~c
 g=Y>>s&1 or p;return P&~c,Q&~c,X&u|v*(not g),Y&u|v*g
T8=lambda T:[[sum(T[c*8+i]for i in R(8)if v>>i&1)for v in R(256)]for c in R(4)]
WP,BP,KP=T8(PW),T8(PB),T8([305-abs(2*f-7)-abs(2*r-7)for f,r in SQ])
PS=lambda T,m:sum(T[c][m>>8*c&255]for c in R(4))
def MO(m,no):return(((m&ER)>>4|(m&O7)>>3|(m&E7)>>5|(m&OR)>>4)&no).bit_count(),(((m&ER)<<4|(m&O7)<<5|(m&E7)<<3|(m&OR)<<4)&no).bit_count()
def E(P,Q,X,Y,sd):
 mw=(P|Q).bit_count();mb=(X|Y).bit_count();no=~(P|Q|X|Y)&4294967295
 sc=PS(WP,P)-PS(BP,X)+PS(KP,Q)-PS(KP,Y)+(mw-mb)*(24-mw-mb)*2
 sc+=4*(MO(P,no)[0]-MO(X,no)[1]+sum(MO(Q,no))-sum(MO(Y,no)))
 sc+=sum(BW[s>>2]for s in B(P&65535&((1<<(((X|Y)&-(X|Y)).bit_length()+3)//4*4)-1)))-sum(BW[7-(s>>2)]for s in B(X&4294901760&-(1<<(((P|Q|1).bit_length()-1)>>2)*4)))
 return sc*(1-2*sd)
def S(P,Q,X,Y,sd,dp,a,b,y,q,G=G,A=A,E=E,TTg=TT.get,HH=HH):
 global ND;ND+=1
 if ND>BUD:raise Ab
 if q>39:return 0
 k=P|Q<<32|X<<64|Y<<96|sd<<128|q*(q>23)<<129;e=TTg(k);tm=e[3]if e else 0;a0=a
 if e and e[0]>=dp and y:
  v=e[1]
  if e[2]==0:return v
  a,b=(max(a,v),b)if e[2]==1 else(a,min(b,v))
  if a>=b:return v
 mv=G(P,Q,X,Y,sd,y<1)
 if not mv:return y-10**5
 if dp<=0 and not mv[0][2]:return E(P,Q,X,Y,sd)
 fk=(Y,Q)[sd];hb=sd<<10
 mv=sorted(((m==tm)*10000+(m[2]>0)*5000+(m[2].bit_count()+(m[2]&fk).bit_count())*40+HH[hb+m[0]*32+m[1]]//8,m)for m in mv)[::-1]
 z=-I;u=mv[0][1];i=0
 for _,m in mv:
  i+=1;st=A(P,Q,X,Y,sd,m);rd=dp-1+(m[2]>0);nq=(q+1)*(m[2]<1)
  if i<2:v=-S(*st,1-sd,rd,-b,-a,y+1,nq)
  else:
   r2=rd-(i>2 and dp>2 and(m[2]or m[3])<1);v=-S(*st,1-sd,r2,-a-1,-a,y+1,nq)
   if a<v and(r2<rd or v<b):v=-S(*st,1-sd,rd,-b,-a,y+1,nq)
  if v>z:z,u=v,m
  a=max(a,v)
  if a>=b:
   if not m[2]:HH[hb+m[0]*32+m[1]]+=dp*dp
   break
 TT[k]=(dp,z,0 if a0<z<b else 1+(z<b),u);BM[y<1]=u;return z
def M(m):return"".join(chr(97+SQ[s][0])+str(SQ[s][1]+1)for s in m[4])
def C(P,Q,X,Y,sd,qp=0):
 global ND,BUD
 mv=G(P,Q,X,Y,sd,1)
 if len(mv)<2:return mv[0]if mv else None
 TT.clear();ND=0;HH[:]=[0]*2048
 ph=(P|Q|X|Y).bit_count();BUD=B0*(10+4*(ph<16)+6*(ph<11)+8*(ph<7))/(10+10*(len(mv)<4));bst=mv[0]
 for dp in R(1,60):
  try:sc=S(P,Q,X,Y,sd,dp,-I,I,0,qp)
  except Ab:break
  bst=BM[1]
  if sc>9e4:break
 return bst
def H(u,d):
 with U.urlopen(U.Request(u,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=9)as x:return json.loads(x.read())
def main():
 BS=os.getenv('MAKEFUN_ENV_URL','').rstrip('/')
 if not BS:C(4095<<20,0,4095,0,1);return
 while 1:
  g=H(BS+'/game',{})
  if g['status']=='done':break
  while g['status'][0]=='y':
   p=g['position'].split();b=[0]*4
   for i,ch in enumerate(p[0]):j='wWbB'.find(ch);b[j]|=(j>-1)<<i
   L=g['legal_moves'];mv=M(C(*b,p[1]=='b',int(p[2])))
   if mv not in L:mv=L[0]
   g=H(BS+'/move',{'game':g['game'],'move':mv})
if __name__=='__main__':main()