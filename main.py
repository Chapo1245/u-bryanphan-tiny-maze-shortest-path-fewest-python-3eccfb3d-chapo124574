import os,re
i=os.getenv('MAKEFUN_INPUT_DIR','/input');n=os.listdir(i)[0];s=open(i+'/'+n).read();r=''
for a in re.split('\d+ \d+',s)[1:]:
 w=a.find('\n',1);h='#'*w;g=h+a+h;f={g.index('S')};e=g.index('E');v=f;d=0
 while f and e not in f:f={x+j for x in f for j in(1,-1,w,-w)if g[x+j]>'#'}-v;v|=f;d+=1
 r+=f'{d if e in f else-1}\n'
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write(r)
