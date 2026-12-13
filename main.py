import glob;f,=glob.glob('/input/*');a=open(f).read().split();o=open('/output/'+f[7:-2]+'out','w');i=1
while a[i:]:
 R,C=map(int,a[i:i+2]);i+=2;g='#'.join(a[i:i+R]);i+=R;d={g.find('S'):0};q=[*d]
 for p in q:
  for n in p+~C,p-~C,p-1,p+1:
   if 0<=n<len(g)and g[n]>'#'and n not in d:d[n]=d[p]+1;q+=n,
 o.write(f"{d.get(g.find('E'),-1)}\n")
