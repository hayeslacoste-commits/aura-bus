# More games at ti84calcwiz.com
z=Exception
m='scored'
l=max
d='quit'
c='dead'
b='vy'
a=str
Z=len
V='alive'
U='gap'
T=int
N='by'
M='x'
L=False
J=True
H='score'
F='pipes'
import random as n
try:import ti_draw as A,ti_system as Q,time as o;W=J
except ImportError:W=L
C,p=319,209
E=196
D=20
I,G=56,12
A0=.55
A1=-5.5
e=4
O=28
R=56
A2=215
q=26
def A3():return D+q,E-R-q
def r(x,randint):A,B=A3();return{M:x,U:randint(A,B),m:L}
def A4(randint):return{N:p/2.-G/2.,b:.0,F:[r(C,randint)],H:0,V:J}
def A5(st,p):
	if p[M]+O<=I or I+G<=p[M]:return L
	A=p[U];B=p[U]+R;return st[N]<A or st[N]+G>B
def A6(st,flap,randint,scale=1.):
	K=scale;A=st
	if not A[V]:return c
	if flap:A[b]=A1
	A[b]+=A0*K;A[N]+=A[b]*K
	for B in A[F]:B[M]-=e*K
	A[F]=[A for A in A[F]if A[M]+O>0];Q=l((A[M]for A in A[F]),default=-9999)
	if Q<=C-A2:A[F].append(r(C,randint))
	if A[N]<D or A[N]+G>=E:A[V]=L;return c
	for B in A[F]:
		if A5(A,B):A[V]=L;return c
	P=L
	for B in A[F]:
		if not B[m]and B[M]+O<I:B[m]=J;A[H]+=1;P=J
	if P:return H
	return'flap'if flap else'ok'
def s():
	while Q.get_key(0)!=0:pass
	while J:
		A=Q.get_key(0)
		if A!=0:
			while Q.get_key(0)!=0:pass
			return A
S=110,185,232
f=222,200,120
g=130,200,90
t=96,186,84
AI=70,150,66
AJ=150,214,120
AK=52,116,50
h=245,205,60
A7=24,44,70
def A8():A.set_color(S[0],S[1],S[2]);A.fill_rect(-1,-1,C+2,E+1);A.set_color(70,150,200);A.fill_rect(-1,D-2,C+2,3);A.set_color(f[0],f[1],f[2]);A.fill_rect(-1,E,C+2,p-E+1);A.set_color(g[0],g[1],g[2]);A.fill_rect(-1,E,C+2,4)
P=G+3
def i():return Q.get_key(0)
def A9(p):
	G=T(p[M]);H=p.get('px',G)
	if H<=G:return
	B=l(0,G+O-1);J=min(C,H+O+2);F=J-B
	if F<2:return
	if B<I+P and J>I:K=p[U];L=K+R;A.fill_rect(B,D,F,K-D);A.fill_rect(B,L,F,E-L)
	else:A.fill_rect(B,D,F,E-D)
def u(p):
	B=T(p[M]);p['px']=B;F=l(0,B);G=min(C,B+O)-F
	if G>=2:H=p[U]+R;A.fill_rect(F,D,G,p[U]-D);A.fill_rect(F,H,G,E-H)
def X(y):
	if y<D:return D
	if y>E-G:return E-G
	return y
def AA(y):B(h);A.fill_rect(I,X(y),P,G)
def K(y,txt):A.draw_text((319-(Z(txt)*10-2))//2,y,txt)
Y=[('NORMAL',4,56,'HIFLP'),('FAST',5,50,'HIFLF'),('INSANE',6,44,'HIFLI')]
def v(name):
	if not W:return 0
	try:return T(list(Q.recall_list(name))[0])
	except z:return 0
def AB(name,v):
	if W:
		try:Q.store_list(name,[float(v)])
		except z:pass
def B(c):A.set_color(c[0],c[1],c[2])
def j(x,y,w,h,c):B(c);A.fill_rect(x,y,w,h);B((c[0]+(255-c[0])*45//100,c[1]+(255-c[1])*45//100,c[2]+(255-c[2])*45//100));A.fill_rect(x,y,w,2);A.fill_rect(x,y,2,h);B((c[0]*55//100,c[1]*55//100,c[2]*55//100));A.fill_rect(x,y+h-2,w,2);A.fill_rect(x+w-2,y,2,h)
def AC():B((110,185,232));A.fill_rect(-1,-1,321,211);B((222,200,120));A.fill_rect(-1,196,321,14);B((130,200,90));A.fill_rect(-1,192,321,5);j(262,-1,42,67,(96,186,84));j(256,66,54,12,(96,186,84));j(44,86,24,18,(245,205,60));B((250,245,250));A.fill_rect(48,92,8,6);B((30,30,30));A.fill_rect(58,90,4,4);B((250,150,40));A.fill_rect(66,94,8,5);B((24,44,70));K(50,'FLAPPY BIRD');B((24,44,70));K(172,'<- ->  pick difficulty');B((30,50,78));K(192,'ENTER play    CLEAR quit')
def k(sel):C,E,F,D=Y[sel];B((110,185,232));A.fill_rect(78,104,164,52);B((255,235,120));K(124,'< '+C+' >');B((255,255,255));K(150,'BEST  '+a(v(D)))
def AD(sel):
	A=sel;AC();k(A)
	while J:
		B=s()
		if B==45:return-1
		if B==105:return A
		if B==24:A=(A-1)%Z(Y);k(A)
		elif B==26:A=(A+1)%Z(Y);k(A)
AE=.05
w,x=(C-40)//2,40
def y(score):C=a(score);B(S);A.fill_rect(w,2,x,D-4);B(A7);A.draw_text(w+(x-(Z(C)*10-2))//2,22,C)
def AF():
	C=A4(n.randint);A8();B(t)
	for M in C[F]:u(M)
	U=X(T(C[N]));AA(U);y(C[H]);Z=C[H];Q=L;a=o.monotonic()
	while C[V]:
		b=o.monotonic();R=(b-a)/AE;a=b
		if R>2.:R=2.
		elif R<.4:R=.4
		f=C[F];g=A6(C,Q,n.randint,R);Q=L
		if g==c:B(S);A.fill_rect(I,U,P,G+1);B(h);A.fill_rect(I,X(T(C[N])),P,G);break
		K=i()
		if K==45:return d,C[H]
		if K in(25,105):Q=J
		W=X(T(C[N]));e=U;j=[id(A)for A in C[F]];B(h);A.fill_rect(I,W,P,G);B(S);Y=W-e
		if Y>0:A.fill_rect(I,e,P,Y+1)
		elif Y<0:A.fill_rect(I,W+G,P,-Y+1)
		for M in C[F]:A9(M)
		for M in f:
			if id(M)not in j:A.fill_rect(-1,D,O+3+1,E-D);break
		K=i()
		if K==45:return d,C[H]
		if K in(25,105):Q=J
		B(t)
		for M in C[F]:u(M)
		U=W
		if C[H]!=Z:y(C[H]);Z=C[H]
		K=i()
		if K==45:return d,C[H]
		if K in(25,105):Q=J
	return'over',C[H]
def AG(score,hi):G,H=130,146;I=(C-G)//2;F=D+(E-D-H)//2;B((255,230,120));A.fill_rect(I,F,G,H);B((26,36,58));A.fill_rect(I+3,F+3,G-6,H-6);B((255,95,70));K(F+32,'GAME OVER');B((235,240,250));K(F+62,'Score  '+a(score));B((255,220,120));K(F+84,'Best   '+a(hi));B((150,172,205));K(F+112,'ENTER again');K(F+132,'CLEAR menu');return s()!=45
def AH():
	global e,R;B=0
	while J:
		B=AD(B)
		if B<0:break
		H,e,R,F=Y[B];D=J
		while D:
			G,E=AF()
			if G==d:D=L
			else:
				C=v(F)
				if E>C:C=E;AB(F,C)
				D=AG(E,C)
	A.clear()
if W:AH()