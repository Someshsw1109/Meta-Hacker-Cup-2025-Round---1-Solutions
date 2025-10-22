''' Author: Somesh Raj, Created on 19-10-2025 '''

# Logic : Prefix XOR with Frequency-Based Combinatorial Counting

import sys, threading, math, itertools, functools, operator
rg = range

def ip(): return sys.stdin.readline
def iv(): return int(ip()())
def ln(): return list(map(int, ip()().split()))
def mk(n): return [0]*(n+1)
def px(a): 
    g=[0]
    for x in a: g.append(g[-1]^x)
    return g
def fr(g):
    d={}
    for x in g: d[x]=d.get(x,0)+1
    return d
def c2(k): return k*(k-1)//2 if k>=2 else 0
def c3(k): return k*(k-1)*(k-2)//6 if k>=3 else 0
def s2(v): return sum(map(c2,v))
def s3(v): return sum(map(c3,v))
def ts(n): return n*(n+1)*(n+2)//6
def df(c2,c3,t): return t-c2-c3
def frv(d): return d.values()
def fm(n,a): 
    g=px(a)
    f=fr(g)
    v=frv(f)
    return df(s2(v),s3(v),ts(n))
def out(t,a): print(f"Case #{t}: {a}")
def lp(t):
    for tc in rg(1,t+1):
        n=iv()
        a=ln()
        out(tc,fm(n,a))
def mn():
    t=iv()
    lp(t)

if __name__=="__main__":
    threading.Thread(target=mn).start()

# @Copyright Somesh Raj