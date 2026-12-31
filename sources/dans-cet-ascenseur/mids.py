import sys
from tl import *
fr=float(sys.argv[1]); print(str([int((a+(b-a)*fr)*FPS) for a,b in zip(CUTS,CUTS[1:])]).replace(' ',''))
