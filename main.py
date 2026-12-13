from glob import*
n=glob('/input/*')[0];a=open(n).read().split();o='';i=1
while a[i:]:
 R,C=map(int,a[i:i+2]);w=C+1;g='#'*w+'#'.join(a[i+2:i+R+2])+'#'*w;i+=R+2
 v=f={g.find('S')};e=g.find('E');s=0
 while f and e not in f:f={p+d for p in f for d in(1,-1,w,-w)if g[p+d]>'#'}-v;v|=f;s+=1
 o+=f'{s*(e in f)or-1}\n'
open('/output/'+n[7:-2]+'out','w').write(o)
