import os
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0];L=open(I+'/'+n).read().split();k=1;A=[]
while k<len(L):
 r,c=map(int,L[k:k+2]);k+=2;W=c+1;G='#'*W+'#'.join(L[k:k+r])+'#'*W;k+=r;s,e=G.find('S'),G.find('E');f={s};v={s};d=0
 while f and e not in f:
  f={y for x in f for y in(x+1,x-1,x+W,x-W)if G[y]!='#'and y not in v};v|=f;d+=1
 A.append(str(d if e in f else -1))
open(O+'/'+n[:-2]+'out','w').write('\n'.join(A)+'\n')