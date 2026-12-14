"""Independent truth tables, brute cuts and replayable transfer certificates."""
import gzip,hashlib,json
from itertools import combinations,product
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def states(n):return [tuple(map(int,format(i,f'0{n}b'))) for i in range(1<<n)]
def pos(x):return int(''.join(str(i) for i in x),2)


def bad_projections(table,n):
    result=[]
    for a,b in combinations(range(n),2):
        other=[j for j in range(n) if j not in (a,b)]
        contexts=[()] if not other else states(len(other))
        for ctx in contexts:
            entries=[]
            for left,right in [(0,0),(0,1),(1,0),(1,1)]:
                x=[0]*n
                for j,v in zip(other,ctx):x[j]=v
                x[a]=left;x[b]=right;entries.append(table[pos(x)])
            delta=entries[0]+entries[3]-entries[1]-entries[2]
            if delta>0:result.append({'pair':[a,b],'other':other,'context':list(ctx),'values':entries,'delta':delta})
    return result


def translated(table,n,flip):
    return [table[pos([x[i]^((flip>>i)&1) for i in range(n)])] for x in states(n)]


def cut_cost(g,labels):
    source_side={-1}|{i for i,v in enumerate(labels) if v==0}
    return sum(c for a,b,c in g['edges'] if a in source_side and b not in source_side)


def check_graph(g,original,n,flip=0):
    assert g['variables']==n and g['nodes']>=n and isinstance(g['offset'],int)
    nodes={-1,-2}|set(range(g['nodes']))
    for a,b,c in g['edges']:assert a in nodes and b in nodes and a!=b and isinstance(c,int) and c>0
    all_cuts={x:cut_cost(g,x) for x in states(g['nodes'])}
    for x in states(n):
        y=tuple(x[i]^((flip>>i)&1) for i in range(n))
        best=min(cost for assignment,cost in all_cuts.items() if assignment[:n]==y)
        assert original[pos(x)]==g['offset']+best
    solution=g['solution'];assert solution['flow']==min(all_cuts.values())==cut_cost(g,solution['labels'])
    assert solution['energy']==g['offset']+solution['flow']==min(original)
    decoded=tuple(solution['labels'][i]^((flip>>i)&1) for i in range(n));assert original[pos(decoded)]==min(original)
    return len(all_cuts),len(original)


def truth(terms,unaries):
    return [sum(table[pos([x[i] for i in scope])] for scope,table in terms.items())+sum(unaries[i][x[i]] for i in range(4)) for x in states(4)]


def replay(terms,trace,unaries):
    current={k:list(v) for k,v in terms.items()};original=truth(current,unaries)
    def count():return sum(len(bad_projections(t,3)) for t in current.values())
    for step in trace:
        assert step['irregular_before']==count() and count()>0
        pair=step['pair'];offending=tuple(step['offending_scope'])
        assert offending in current
        transfers=step['transfers'];assert sum(t['subtract_pair11'] for t in transfers)==0
        assert {tuple(t['scope']) for t in transfers}=={s for s in current if set(pair)<=set(s)}
        # Directly apply each logged pair function, then verify full energy.
        for t in transfers:
            scope=tuple(t['scope']);amount=t['subtract_pair11']
            if scope!=offending:
                positions=[scope.index(i) for i in pair];third=next(i for i in range(3) if i not in positions);values=[]
                for bit in [0,1]:
                    four=[]
                    for a,b in [(0,0),(0,1),(1,0),(1,1)]:
                        x=[0]*3;x[positions[0]]=a;x[positions[1]]=b;x[third]=bit;four.append(current[scope][pos(x)])
                    values.append(four[0]+four[3]-four[1]-four[2])
                assert amount==max(values)
            for i,x in enumerate(states(3)):
                if all(x[scope.index(j)]==1 for j in pair):current[scope][i]-=amount
        assert truth(current,unaries)==original
        assert {tuple(t['scope']):t['table'] for t in step['terms_after']}==current
        assert step['irregular_after']==count()<step['irregular_before']
    assert count()==0
    return current


def main():
    out=ROOT/'results';assert not (out/'FIRST_FAILURE.txt').exists();terminal=json.loads((out/'terminal.json').read_text());assert terminal['state']=='completed'
    bundles={}
    for item in json.loads((out/'manifest.json').read_text()):
        raw=gzip.decompress((out/item['file']).read_bytes());assert hashlib.sha256(raw).hexdigest()==item['uncompressed_sha256'];records=json.loads(raw);assert len(records)==item['records'];bundles[item['file']]=records
    rows=bundles['tables.json.gz'];expected=[]
    for n,domain in [(1,[-2,-1,0,1,2]),(2,[-1,0,1]),(3,[-1,0,1])]:
        expected.extend((n,list(t)) for t in product(domain,repeat=2**n))
    assert len(rows)==len(expected)==6667
    counts={'table_cases':0,'accepted_graphs':0,'refusals':0,'brute_graph_cuts':0,'assignment_graph_identities':0,'factor_cases':0,'transfer_steps':0}
    for i,(row,(n,t)) in enumerate(zip(rows,expected)):
        assert row['id']==i and row['arity']==n and row['table']==t and row['original_minimum']==min(t)
        bad=bad_projections(t,n) if n>1 else [];assert row['original_regular']==(not bad)
        candidates=[]
        for mask in range(1<<n):
            table=translated(t,n,mask);b=bad_projections(table,n) if n>1 else []
            candidates.append(b)
        accepted=[mask for mask,b in enumerate(candidates) if not b];cert=row['certificate']
        if accepted:
            mask=min(accepted);assert cert['state']=='accepted' and cert['flip_mask']==mask and cert['transformed_table']==translated(t,n,mask)
            assert cert['attempted']==[{'mask':m,'witness':candidates[m][0]} for m in range(mask)]
            a,b=check_graph(cert['graph'],t,n,mask);counts['brute_graph_cuts']+=a;counts['assignment_graph_identities']+=b;counts['accepted_graphs']+=1
            assert row['assignment_energies']==t;assert t[pos(row['decoded_minimizer'])]==min(t)
        else:
            assert cert['state']=='refused_this_route';assert cert['attempted']==[{'mask':m,'witness':candidates[m][0]} for m in range(1<<n)];counts['refusals']+=1
        counts['table_cases']+=1
    factors=bundles['factors.json.gz'];cohort=list(product(product([1,3],repeat=4),combinations(range(4),2),[-3,-2,-1,1,2,3]));assert len(factors)==len(cohort)==576
    scopes=list(combinations(range(4),3));unaries=[[-1,2],[0,-2],[3,1],[-2,-2]]
    for i,(row,(weights,pair,shift)) in enumerate(zip(factors,cohort)):
        assert row['id']==i and row['base_weights']==list(weights) and row['shift_pair']==list(pair) and row['shift']==shift and row['unaries']==unaries
        terms={scope:[0]*7+[-weight] for scope,weight in zip(scopes,weights)};affected=[s for s in scopes if set(pair)<=set(s)]
        for scope,sgn in zip(affected,[1,-1]):
            for k,x in enumerate(states(3)):
                if all(x[scope.index(j)] for j in pair):terms[scope][k]+=sgn*shift
        assert {tuple(t['scope']):t['table'] for t in row['factors']}==terms
        original=truth(terms,unaries);assert row['original_energies']==original and not bad_projections(original,4)
        assert row['naive_term_gate']==all(not bad_projections(t,3) for t in terms.values())
        final=replay(terms,row['regrouping'],unaries);assert final=={tuple(t['scope']):t['table'] for t in row['regrouped_factors']}
        a,b=check_graph(row['graph'],original,4);counts['brute_graph_cuts']+=a;counts['assignment_graph_identities']+=b;assert row['assignment_energies']==original
        counts['factor_cases']+=1;counts['transfer_steps']+=len(row['regrouping'])
    summary=json.loads((out/'summary.json').read_text())
    for s in summary['tables']:
        selected=[r for r in rows if r['arity']==s['arity']];assert s['cases']==len(selected)
        assert s['regular_without_flip']==sum(r['original_regular'] for r in selected)
        assert s['accepted_after_nonzero_flip']==sum(r['certificate']['state']=='accepted' and r['certificate']['flip_mask']>0 for r in selected)
        assert s['refused_by_route']==sum(r['certificate']['state']!='accepted' for r in selected)
        assert s['accepted_minimum_mismatches']==s['assignment_representation_mismatches']==0
    assert summary['factor_cases']==summary['factor_regrouped_exact']==576
    assert summary['factor_naive_gate_accepts']==sum(r['naive_term_gate'] for r in factors)
    assert summary['regrouping_steps']==sum(len(r['regrouping']) for r in factors)
    print(json.dumps({'state':'passed','checks':counts},indent=2))

if __name__=='__main__':main()
