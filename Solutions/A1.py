''' Author - Somesh Raj, Created on 18-10-2025 '''

# Write your code 

# Approach : "Maximum Adjacent Difference" or "Maximum Consecutive Difference"

import sys
import math as mth
rg = range

def rd():
    return sys.stdin.read().strip().split()

def gi(v):
    return int(v)

def sm(a, b):
    return abs(a - b)

def mx(a):
    return max(a)

def ap(a, v):
    a.append(v)

def jn(a):
    return "\n".join(a)

def wt(v):
    sys.stdout.write(v)

def gp(dt, i, n):
    return list(map(int, dt[i:i+n]))

def df(a, n):
    return [sm(a[i], a[i+1]) for i in rg(n-1)]

def rs(a, n):
    if n == 1:
        return 0
    return mx(df(a, n))

def cs(tc, v):
    return f"Case #{tc}: {v}"

def lp(dt):
    t = gi(dt[0])
    i = 1
    o = []
    for c in rg(1, t + 1):
        n = gi(dt[i]); i += 1
        a = gp(dt, i, n); i += n
        ap(o, cs(c, rs(a, n)))
    return o

def slv():
    dt = rd()
    o = lp(dt)
    wt(jn(o))

def main():
    slv()

if __name__ == "__main__":
    main()


# @Copyright Somesh Raj