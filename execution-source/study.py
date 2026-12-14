"""Finite complete table and crafted factorization conformance census."""
import gzip,hashlib,json,time,traceback
from itertools import combinations,product
from pathlib import Path
from energy import Graph,bits,index,value,violations,transform,compile_table,aggregate,regroup

ROOT=Path(__file__).resolve().parent


def represent_every_assignment(g,original,n,flip=0):
    energies=[]
    for x in bits(n):
        y=tuple(x[i]^((flip>>i)&1) for i in range(n))
        represented=g.offset+min(g.cut(y+z) for z in bits(g.n-n))
        assert represented==value(original,x),(original,x,represented,value(original,x))
        energies.append(represented)
    return energies


def main():
    out=ROOT/'results'
    if out.exists():raise SystemExit('First results already exist; refusing overwrite.')
    out.mkdir();start=time.monotonic();tables=[];factor_rows=[]
    try:
        for n,domain in [(1,[-2,-1,0,1,2]),(2,[-1,0,1]),(3,[-1,0,1])]:
            for values in product(domain,repeat=1<<n):
                table=list(values);certificate,g=compile_table(table,n);record={'id':len(tables),'arity':n,'table':table,'original_regular':not violations(table,n),'original_minimum':min(table),'certificate':certificate}
                if g:
                    mask=certificate['flip_mask'];record['assignment_energies']=represent_every_assignment(g,table,n,mask)
                    decoded=tuple(certificate['graph']['solution']['labels'][i]^((mask>>i)&1) for i in range(n))
                    assert value(table,decoded)==min(table)==certificate['graph']['solution']['energy'];record['decoded_minimizer']=decoded
                tables.append(record)
            print(json.dumps({'arity_completed':n,'table_cases':len(tables)}),flush=True)
        scopes=list(combinations(range(4),3));unaries=[[-1,2],[0,-2],[3,1],[-2,-2]]
        for weights,pair,shift in product(product([1,3],repeat=4),combinations(range(4),2),[-3,-2,-1,1,2,3]):
            factors={scope:[0]*7+[-weight] for scope,weight in zip(scopes,weights)};related=[scope for scope in scopes if set(pair)<=set(scope)]
            for scope,direction in zip(related,[1,-1]):
                for pos,x in enumerate(bits(3)):
                    if all(x[scope.index(i)] for i in pair):factors[scope][pos]+=direction*shift
            original=aggregate(factors,4,unaries);naive=all(not violations(t,3) for t in factors.values());assert not violations(original,4)
            changed,trace=regroup(factors,4);assert aggregate(changed,4,unaries)==original
            g=Graph(4)
            for i,t in enumerate(unaries):g.unary(i,*t)
            for scope in scopes:g.triple(scope,changed[scope])
            energies=represent_every_assignment(g,original,4);cert=g.certificate();assert cert['solution']['energy']==min(original)
            assert value(original,cert['solution']['labels'][:4])==min(original)
            factor_rows.append({'id':len(factor_rows),'base_weights':weights,'shift_pair':pair,'shift':shift,'unaries':unaries,'factors':[{'scope':k,'table':factors[k]} for k in scopes],'original_energies':original,'naive_term_gate':naive,'regrouping':trace,'regrouped_factors':[{'scope':k,'table':changed[k]} for k in scopes],'graph':cert,'assignment_energies':energies})
        manifest=[]
        for name,records in [('tables.json.gz',tables),('factors.json.gz',factor_rows)]:
            body=(json.dumps(records,separators=(',',':'),sort_keys=True)+'\n').encode();(out/name).write_bytes(gzip.compress(body,mtime=0));manifest.append({'file':name,'records':len(records),'uncompressed_sha256':hashlib.sha256(body).hexdigest()})
        stats=[]
        for n in [1,2,3]:
            rows=[r for r in tables if r['arity']==n];stats.append({'arity':n,'cases':len(rows),'regular_without_flip':sum(r['original_regular'] for r in rows),'accepted_after_nonzero_flip':sum(r['certificate']['state']=='accepted' and r['certificate']['flip_mask']>0 for r in rows),'refused_by_route':sum(r['certificate']['state']!='accepted' for r in rows),'accepted_minimum_mismatches':0,'assignment_representation_mismatches':0})
        summary={'tables':stats,'factor_cases':len(factor_rows),'factor_naive_gate_accepts':sum(r['naive_term_gate'] for r in factor_rows),'factor_regrouped_exact':len(factor_rows),'regrouping_steps':sum(len(r['regrouping']) for r in factor_rows),'scope':'Authored integer conformance and known preprocessing, not image quality or new graph-cut theorem'}
        (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');(out/'terminal.json').write_text(json.dumps({'state':'completed','table_cases':len(tables),'factor_cases':len(factor_rows),'elapsed_seconds':time.monotonic()-start},indent=2)+'\n')
    except BaseException:
        (out/'FIRST_FAILURE.txt').write_text(traceback.format_exc());raise

if __name__=='__main__':main()
