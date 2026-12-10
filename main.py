import os
from bisect import bisect_left as b
f=next(iter(os.listdir('/input')));a=list(map(int,open('/input/'+f).read().split()));t=a.pop(0);o=[]
for _ in range(t):
 p=[]
 for _ in range(a.pop(0)):
  x=a.pop(0);k=b(p,x);p[k:k+1]=[x]
 o.append(str(len(p)))
open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')
