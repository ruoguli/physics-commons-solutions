#!/usr/bin/env python3
"""Independent recipe legality and RUP-coverage verification; standard library only."""
import itertools,json,sys
from pathlib import Path

def check(mode):
 base=Path(__file__).resolve().parents[1];data=json.loads((base/f'results/{mode}_recipes.json').read_text())
 if mode.startswith('strip'):
  dims={'strip2':(2,3),'strip3':(3,6),'strip4':(4,7),'strip5':(5,6)}
  w,h=dims[mode];boundary_vertices={(x,h-1) for x in range(w)};initial_pairs=[];target_pairs=[((x,0),(x,1)) for x in range(w)]
 elif mode in ['base54peel','base63peel','base46peel']:
  w,h={'base54peel':(5,4),'base63peel':(6,3),'base46peel':(4,6)}[mode]
  boundary_vertices=set();initial_pairs=[]
  target_pairs=[((x,0),(x,1)) for x in range(w)] if mode=='base54peel' else [((x,0),(x+1,0)) for x in range(0,w,2)]
 elif mode.startswith('base'):
  w,h=map(int,mode.removeprefix('base'));boundary_vertices=set();initial_pairs=[]
  target_pairs=[((x,y),(x,y+1)) for x in range(w) for y in range(0,h-1,2)]
  if h%2:target_pairs += [((x,h-1),(x+1,h-1)) for x in range(0,w,2)]
 else:
  w,h=(8,6) if mode in ['middle','midone','midtwo'] else (6,6)
  prep=0 if mode in ['start','seed'] else (2 if mode=='extend' else 4)
  finish=2 if mode=='seed' else (4 if mode in ['start','extend','midone'] else 6)
  boundary_vertices={(x,y) for x in range(w) for y in range(h) if (y==5 or (x==0 and mode not in ['start','seed','extend']) or (x==w-1 and mode!='end')) and not(y<2 and x<prep)}
  initial_pairs=[((x,y),(x+1,y)) for x in range(0,prep,2) for y in range(2)]
  target_pairs=[((x,y),(x+1,y)) for x in range(0,finish,2) for y in range(2)]
  if mode=='midone':target_pairs.append(((4,0),(4,1)))
  if mode=='midtwo':initial_pairs.append(((4,0),(4,1)))
 coords=list(itertools.product(range(w),range(h)))
 edges=[(a,b) for a,b in itertools.combinations(coords,2) if (b[0]-a[0],b[1]-a[1]) in [(1,0),(0,1),(1,-1)]]
 assert data['edge_order']==[[list(a),list(b)] for a,b in edges]
 assert data['complete'];cycles=data['cycles']
 for c in cycles:
  assert len(c)==4 and len(set(c))==4
  vs={v for i in c for v in edges[i]}
  assert len(vs)==4 and all(sum(v in edges[i] for i in c)==2 for v in vs)
 initial=[edges.index(e) for e in initial_pairs];target=[edges.index(e) for e in target_pairs]
 assert sorted(initial)==data['initial_edges'] and sorted(target)==data['target_edges']
 maxmoves=0
 for rule in data['recipes']:
  state=set(rule['required']);assert len(state)==len(rule['required'])
  vertices=[v for i in state for v in edges[i]];support=set(vertices);assert len(vertices)==len(support)
  for move in rule['moves']:
   c=set(cycles[move]);assert len(state&c)==2
   state^=c
   vertices=[v for i in state for v in edges[i]]
   assert len(vertices)==len(set(vertices)) and set(vertices)==support
  assert set(target)<=state
  maxmoves=max(maxmoves,len(rule['moves']))
 # Reconstruct the full coverage CNF from graph geometry and rule preconditions.
 clauses=[]
 for x,y in coords:
  incident=[i+1 for i,e in enumerate(edges) if (x,y) in e]
  boundary=(x,y) in boundary_vertices
  if not boundary:clauses.append(incident)
  clauses.extend([-a,-b] for a,b in itertools.combinations(incident,2))
 clauses.extend([i+1] for i in initial)
 clauses.extend([-i-1 for i in rule['required']] for rule in data['recipes'])
 input_rows=[]
 for line in (base/f'results/{mode}_coverage.cnf').read_text().splitlines():
  if line.startswith(('p','c')):continue
  v=list(map(int,line.split()));assert v.pop()==0;input_rows.append(v)
 assert input_rows==clauses
 core=[]
 for line in (base/f'results/{mode}_core.cnf').read_text().splitlines():
  if line.startswith(('p','c')):continue
  v=list(map(int,line.split()));assert v.pop()==0;core.append(v)
 for c in core:assert c in clauses
 known={i+1:c for i,c in enumerate(core)};steps=0;empty=False
 for line in (base/f'results/{mode}_core.lrat').read_text().splitlines():
  words=list(map(int,line.split()));ident=words.pop(0);sep=words.index(0);c=words[:sep];hints=words[sep+1:];assert hints.pop()==0
  assert ident not in known and all(h>0 for h in hints)
  assigned={};conflict=False
  for lit in c:
   val=lit<0
   if abs(lit) in assigned and assigned[abs(lit)]!=val:conflict=True
   assigned[abs(lit)]=val
  for hint in hints:
   if conflict:break
   source=known[hint];unset=[]
   for lit in source:
    if abs(lit) in assigned:
     assert assigned[abs(lit)]!=(lit>0),'satisfied clause in RUP hints'
    else:unset.append(lit)
   assert len(unset)<=1,'non-unit propagation hint'
   if not unset:conflict=True
   else:assigned[abs(unset[0])]=unset[0]>0
  assert conflict,'RUP addition not established'
  known[ident]=c;steps+=1
  if not c:empty=True;break
 assert empty
 result={'mode':mode,'verified':True,'recipes':len(data['recipes']),'maximum_moves':maxmoves,'coverage_clauses':len(clauses),'unsat_core_clauses':len(core),'rup_proof_steps':steps}
 (base/f'results/{mode}_recipes.verified.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result),flush=True)
if __name__=='__main__':
 for mode in sys.argv[1:]:check(mode)
