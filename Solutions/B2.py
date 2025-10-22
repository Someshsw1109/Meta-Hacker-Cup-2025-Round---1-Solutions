''' Author: Somesh Raj, Created on 18-10-2025 '''

# Logic - factorization + combinatorial DP/DFS.

import sys, random, math
sys.setrecursionlimit(10**7)
MOD = 10**9 + 7
rg = range

def r1(): return sys.stdin.read().split()

def r2(d, i): return int(d[i])

def r3(n):
    if n < 2: 
        return False
    small = (2,3,5,7,11,13,17,19,23,29)
    for p in small:
        if n % p == 0:
            if n == p:
                # n is a small prime -> compute d,s and return tuple
                d = n-1; s = 0
                while d & 1 == 0:
                    d >>= 1; s += 1
                return (n, d, s)
            else:
                return False
    d = n-1; s = 0
    while d & 1 == 0:
        d >>= 1; s += 1
    return (n, d, s)

def wt(a, n, d, s):
    x = pow(a, d, n)
    if x == 1 or x == n-1: return False
    for _ in rg(s-1):
        x = (x*x) % n
        if x == n-1: return False
    return True

def ip(n):
    pr = r3(n)
    if pr is False: return False
    n2, d, s = pr
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a % n2 == 0: continue
        if wt(a, n2, d, s): return False
    return True

def pr(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    while True:
        c = random.randrange(1, n-1)
        x = random.randrange(2, n-1)
        y = x
        d = 1
        while d == 1:
            x = (x*x + c) % n
            y = (y*y + c) % n
            y = (y*y + c) % n
            d = math.gcd(abs(x-y), n)
        if d != n:
            return d

def fc(n, o):
    if n == 1: return
    if ip(n):
        o.append(n); return
    d = pr(n)
    fc(d, o); fc(n//d, o)

def iv(E):
    inv = [1]*(E+1)
    for i in rg(2, E+1):
        inv[i] = (MOD - (MOD//i) * inv[MOD%i] % MOD) % MOD
    return inv

def c1_build(N, e, inv):
    C1 = [1]*(e+1)
    for x in rg(1, e+1):
        C1[x] = (C1[x-1] * ((N-1 + x) % MOD) % MOD) * inv[x] % MOD
    return C1

def bf(e, C1):
    return [ (C1[x] * C1[e-x]) % MOD for x in rg(e+1) ]

def ppw(e, p):
    a = [1]*(e+1)
    for x in rg(1, e+1):
        a[x] = a[x-1] * p
    return a

def mk_pool(pe, N, inv):
    p, e = pe
    C1 = c1_build(N, e, inv)
    F = bf(e, C1)
    P = ppw(e, p)
    return (e, F, P)

def mp_build(fac):
    mp = {}
    for p in fac:
        mp[p] = mp.get(p, 0) + 1
    return list(mp.items())

def mk_pools(prs, N, inv):
    out = []
    for pe in prs:
        out.append(mk_pool(pe, N, inv))
    return out

def df_start(pools, A):
    ans = [0]
    def dr(i, cur, prod):
        if i == len(pools):
            ans[0] = (ans[0] + prod) % MOD
            return
        e, F, P = pools[i]
        for x in rg(e+1):
            nd = cur * P[x]
            if nd > A: break
            dr(i+1, nd, prod * F[x] % MOD)
    dr(0, 1, 1)
    return ans[0]

def parse_one(data, idx):
    N = r2(data, idx); A = r2(data, idx+1); B = r2(data, idx+2)
    return N, A, B

def iv_wrap(): return iv(60)

def build_out(t, data):
    inv = iv_wrap()
    idx = 1
    out = []
    for tc in rg(1, t+1):
        N, A, B = parse_one(data, idx)
        idx += 3
        fac = []
        fc(B, fac)
        prs = mp_build(fac)
        pools = mk_pools(prs, N, inv)
        res = df_start(pools, A)
        out.append(f"Case #{tc}: {res}")
    return out

def wout(lines):
    sys.stdout.write("\n".join(lines))

def mn():
    data = r1()
    if not data:
        return
    t = r2(data, 0)
    out = build_out(t, data)
    wout(out)

if __name__ == "__main__":
    mn()

# @Copyright Somesh Raj