"""Coordinate-only cross-check, including all exterior corner options."""
from itertools import product
def star(p):
 x,y=p
 return {(x+1,y),(x-1,y),(x,y+1),(x,y-1)}
for size in (4,5):
 V=set(product(range(size),repeat=2))
 count=[0,0,0,0]
 def tree(rem,S,D):
  if not rem:
   count[0]+=1
   options=[star(z)-V for z in V-S-D]
   if any(not opts for opts in options):return
   count[1]+=1
   hard={next(iter(opts)) for opts in options if len(opts)==1}
   if any(hard&star(z) for z in hard):return
   count[2]+=1
   for vector in product(*options):
    if all(not set(vector)&star(z) for z in vector):
     count[3]+=1;return
   return
  z=min(rem)
  tree(rem-{z},S,D)
  tree(rem-{z}-star(z),S|{z},D|star(z))
 tree(V,set(),set())
 print(size,count)
 assert count == {4:[1234,514,418,346],5:[55447,8886,5864,4883]}[size]
