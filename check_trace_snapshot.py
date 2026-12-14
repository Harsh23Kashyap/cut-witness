"""A multi-transfer certificate must retain each intermediate factor table."""
from itertools import combinations
from energy import bits,regroup
from check_results import replay

scopes=list(combinations(range(4),3));terms={s:[0]*7+[-1] for s in scopes}
for pair,amount in [((0,1),2),((0,2),3)]:
    targets=[s for s in scopes if set(pair)<=set(s)]
    for scope,sign in zip(targets,[1,-1]):
        for i,x in enumerate(bits(3)):
            if all(x[scope.index(j)] for j in pair):terms[scope][i]+=sign*amount
final,trace=regroup(terms,4)
assert len(trace)>=2
checked=replay(terms,trace,[[0,0]]*4)
assert final==checked
print('PASS: independently replayed multi-transfer snapshots retain intermediate tables.')
