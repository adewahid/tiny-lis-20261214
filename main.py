import bisect,glob
f,=glob.glob('/input/*')
w=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):j=bisect.bisect(d,x-1);d[j:j+1]=x,
 print(len(d),file=w)