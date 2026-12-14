import os
i=os.listdir('/input')[0]
t=iter(open('/input/'+i).read().split());next(t);a=''
for R in t:
 next(t);m='\n'.join(map(next,[t]*int(R)));W=m.find('\n')+1;o=0
 for c in m:o+=o+(c>'(')
 L=len(m)-1;f=1<<L-m.find('S');E=1<<L-m.find('E');d=0
 while f and not f&E:f=(f*2|f//2|f<<W|f>>W)&o;o-=f;d+=1
 a+=f'{d if f else-1}\n'
open('/output/'+i[:-2]+'out','w').write(a)