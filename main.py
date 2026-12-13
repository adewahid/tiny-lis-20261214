import bisect,glob
f,=glob.glob('/input/*')
w=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=w)
