import os,sys
T=bytes.maketrans(b'#SE.0',b'01110')
def solve(data):
	tk=data.split();out=''
	n=int(tk[0]);i=1
	for _ in range(n):
		R,C=int(tk[i]),int(tk[i+1]);i+=2
		rows=tk[i:i+R];i+=R;W=C+1
		g=b'0'.join(rows)
		op=int(g.translate(T)[::-1],2)
		si=g.find(b'S');ei=g.find(b'E')
		ff=1<<si;e=1<<ei;af=op&~ff;df=0;ans=-1;sm=0;mk=0
		while ans<0 and ff:
			while ff:
				for _ in range(8):
					a=(ff<<1|ff>>1|ff<<W|ff>>W)&af;df+=1
					if a&e:ans=df;break
					af^=a
					b=(a<<1|a>>1|a<<W|a>>W)&af;df+=1
					if b&e:ans=df;break
					af^=b
					c=(b<<1|b>>1|b<<W|b>>W)&af;df+=1
					if c&e:ans=df;break
					af^=c
					ff=(c<<1|c>>1|c<<W|c>>W)&af;df+=1
					if ff&e:ans=df;break
					af^=ff
					if not ff:break
				if ans>=0 or not ff:break
				if ff&-ff==ff:
					sm+=32
					if sm>=256:break
				else:sm=0
			if ans>=0 or not ff:break
			if not mk:
				mk=1;O=op;MS=[];KS=(1,2,4,8,16,32,64);KW=tuple(k*W for k in KS)
				for sh in (1,-1,W,-W):
					m=[O];st=abs(sh)
					for k in KS[:-1]:m.append(m[-1]&(m[-1]>>k*st if sh>0 else m[-1]<<k*st))
					MS.append(m)
				Jv=O&(O>>W|O<<W);Jh=O&(O>>1|O<<1)
			af|=ff;bk=[0]*20000;bk[df]=ff;d=df;mx=df;ff=0
			while d<=mx:
				B=bk[d]&af;bk[d]=0
				if not B:d+=1;continue
				if B&e:ans=d;break
				if B.bit_count()>24:
					ff=B;df=d;af&=~B;sm=0;break
				af&=~B
				while B:
					y=B&-B;B^=y;yp=y.bit_length()-1
					for ma,mb,ks,J,vt in ((MS[0],MS[1],KS,Jv,1),(MS[2],MS[3],KW,Jh,W)):
						if not (y<<vt|y>>vt)&af:continue
						h=y
						for k,m in zip(ks,ma):h|=h>>k&m
						for k,m in zip(ks,mb):h|=h<<k&m
						h&=af
						if h&e:
							k=d+abs(ei-yp)//vt;bk[k]|=e;mx=max(mx,k)
						J&=h
						while J:
							l=J&-J;J^=l;k=d+abs(l.bit_length()-1-yp)//vt;bk[k]|=l;mx=max(mx,k)
				d+=1
		out+=f'{ans}\n'
	return out.encode()
try:nm=os.listdir('/input')[0]
except:nm=''
if nm:
	with open('/input/'+nm,'rb') as f,open('/output/'+nm.rsplit('.',1)[0]+'.out','wb') as o:o.write(solve(f.read()))
else:os.write(1,solve(sys.stdin.buffer.read()))
os._exit(0)