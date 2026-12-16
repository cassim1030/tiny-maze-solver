import os
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
t=open(I+'/'+f).read().split();i=1;a=[]
while i<len(t):
 R,C=map(int,t[i:i+2]);i+=2;g='\n'.join(t[i:i+R]);i+=R;W=C+1;e=g.index('E')
 s={g.index('S')};v={*s};d=0
 while s and e not in v:
  d+=1;s={q for p in s for q in(p-1,p+1,p-W,p+W)if 0<=q<len(g)and g[q]>'#'}-v;v|=s
 a+=d if e in v else-1,
open(O+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,a)))
