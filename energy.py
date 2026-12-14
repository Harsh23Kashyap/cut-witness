"""Integer source-formula graph construction with explicit energy provenance."""
from collections import defaultdict,deque
from itertools import combinations,product


def bits(n):return list(product((0,1),repeat=n))
def index(x):return sum(value << (len(x)-1-i) for i,value in enumerate(x))
def value(table,x):return table[index(x)]


def projections(table,n):
    for pair in combinations(range(n),2):
        other=[i for i in range(n) if i not in pair]
        for context in bits(n-2):
            terms=[]
            for a,b in [(0,0),(0,1),(1,0),(1,1)]:
                x=[0]*n
                for i,v in zip(other,context):x[i]=v
                x[pair[0]],x[pair[1]]=a,b;terms.append(value(table,x))
            yield {'pair':list(pair),'other':other,'context':list(context),'values':terms,'delta':terms[0]+terms[3]-terms[1]-terms[2]}


def violations(table,n):return [p for p in projections(table,n) if p['delta']>0] if n>1 else []
def transform(table,n,mask):return [value(table,tuple(y[i]^((mask>>i)&1) for i in range(n))) for y in bits(n)]


class Graph:
    def __init__(self,n):self.n=n;self.variables=n;self.offset=0;self.edges=[]
    def edge(self,u,v,c):
        assert isinstance(c,int) and c>=0,(u,v,c)
        if c:self.edges.append((u,v,c))
    def unary(self,v,a,b):
        self.offset+=min(a,b)
        if b>a:self.edge(-1,v,b-a)
        elif a>b:self.edge(v,-2,a-b)
    def pair(self,scope,table):
        assert not violations(table,2)
        i,j=scope;A,B,C,D=table;self.offset+=A
        self.unary(i,0,C-A);self.unary(j,0,D-C);self.edge(i,j,B+C-A-D)
    def triple(self,scope,table):
        assert not violations(table,3)
        i,j,k=scope;A,B,C,D,E,F,G,H=table;P=A+D+F+G-B-C-E-H
        u=self.n;self.n+=1
        if P>=0:
            self.offset+=A-P
            self.unary(i,0,F-B);self.unary(j,0,G-E);self.unary(k,0,D-C)
            self.edge(j,k,B+C-A-D);self.edge(k,i,B+E-A-F);self.edge(i,j,C+E-A-G)
            for a,b in [(i,u),(j,u),(k,u),(u,-2)]:self.edge(a,b,P)
        else:
            self.offset+=H+P
            self.unary(i,C-G,0);self.unary(j,B-D,0);self.unary(k,E-F,0)
            self.edge(k,j,F+G-E-H);self.edge(i,k,D+G-C-H);self.edge(j,i,D+F-B-H)
            for a,b in [(u,i),(u,j),(u,k),(-1,u)]:self.edge(a,b,-P)
    def solve(self):
        residual=defaultdict(int);adj=defaultdict(set)
        for u,v,c in self.edges:residual[u,v]+=c;adj[u].add(v);adj[v].add(u)
        flow=0;augmentations=[]
        while True:
            parent={-1:None};q=deque([-1])
            while q and -2 not in parent:
                u=q.popleft()
                for v in sorted(adj[u]):
                    if v not in parent and residual[u,v]>0:parent[v]=u;q.append(v)
            if -2 not in parent:break
            path=[];v=-2
            while parent[v] is not None:u=parent[v];path.append((u,v));v=u
            amount=min(residual[e] for e in path);flow+=amount
            for u,v in path:residual[u,v]-=amount;residual[v,u]+=amount
            augmentations.append({'path':list(reversed(path)),'amount':amount})
        reachable={-1};q=deque([-1])
        while q:
            u=q.popleft()
            for v in adj[u]:
                if v not in reachable and residual[u,v]>0:reachable.add(v);q.append(v)
        labels=[0 if i in reachable else 1 for i in range(self.n)]
        assert self.cut(labels)==flow
        return {'flow':flow,'energy':flow+self.offset,'labels':labels,'augmentations':augmentations}
    def cut(self,labels):
        x={i:b for i,b in enumerate(labels)};x[-1]=0;x[-2]=1
        return sum(c for u,v,c in self.edges if x[u]==0 and x[v]==1)
    def certificate(self):return {'variables':self.variables,'nodes':self.n,'offset':self.offset,'edges':self.edges,'solution':self.solve()}


def compile_table(table,n):
    attempted=[]
    for mask in range(1<<n):
        changed=transform(table,n,mask);bad=violations(changed,n)
        if not bad:
            g=Graph(n)
            if n==1:g.unary(0,*changed)
            elif n==2:g.pair((0,1),changed)
            elif n==3:g.triple((0,1,2),changed)
            else:raise ValueError('Single table route supports arity1–3 only')
            return {'state':'accepted','flip_mask':mask,'transformed_table':changed,'attempted':attempted,'graph':g.certificate()},g
        attempted.append({'mask':mask,'witness':bad[0]})
    return {'state':'refused_this_route','attempted':attempted},None


def aggregate(factors,n,unaries=None):
    return [sum(value(table,tuple(x[i] for i in scope)) for scope,table in factors.items())+sum(unaries[i][x[i]] for i in range(n)) if unaries else sum(value(table,tuple(x[i] for i in scope)) for scope,table in factors.items()) for x in bits(n)]


def regroup(factors,n):
    terms={tuple(k):list(v) for k,v in factors.items()}
    for scope in combinations(range(n),3):terms.setdefault(scope,[0]*8)
    original=aggregate(terms,n);assert not violations(original,n)
    trace=[]
    def count():return sum(len(violations(t,3)) for t in terms.values())
    while count():
        before=count()
        scope=next(k for k in sorted(terms) if violations(terms[k],3));bad=violations(terms[scope],3)[0]
        pair=tuple(scope[i] for i in bad['pair']);related=[k for k in sorted(terms) if set(pair)<=set(k)]
        shifts={}
        for k in related:
            if k==scope:continue
            local=tuple(k.index(i) for i in pair)
            shifts[k]=max(p['delta'] for p in projections(terms[k],3) if tuple(p['pair'])==local)
        shifts[scope]=-sum(shifts.values())
        for k,C in shifts.items():
            for position,x in enumerate(bits(3)):
                if all(x[k.index(i)] for i in pair):terms[k][position]-=C
        after=count();assert after<before;assert aggregate(terms,n)==original
        trace.append({'offending_scope':scope,'pair':pair,'transfers':[{'scope':k,'subtract_pair11':shifts[k]} for k in sorted(shifts)],'irregular_before':before,'irregular_after':after,'terms_after':[{'scope':k,'table':list(terms[k])} for k in sorted(terms)]})
    return terms,trace
