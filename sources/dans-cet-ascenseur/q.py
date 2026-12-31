import sys
from tl import *
W=eval(sys.argv[1]); o=[]
for k,(n,a) in enumerate(SH):
    for q in W.get(n,()): o.append(int((a+(CUTS[k+1]-a)*q)*24))
print(str(o).replace(' ',''))
