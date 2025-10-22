''' Author - Somesh Raj, Created on 18-10-2025 '''

# Logic/Approac : Disjoint Set Union (DSU) / Union-Find + Minimum Spanning Tree (MST)

import sys, threading

def a1(): return sys.stdin.buffer.read().split()
def a2(a, i, n): return list(map(int, a[i:i+n]))
def a3(n): return list(range(n+1))
def a4(n): return [0]*(n+1)
def a5(p, x): return x if p[x]==x else a5u(p, x)
def a5u(p, x):
    p[x] = a5(p, p[x])
    return p[x]
def a6(p, r, a, b):
    a, b = a5(p, a), a5(p, b)
    if a==b: return 0
    if r[a]<r[b]: p[a]=b
    else:
        p[b]=a
        if r[a]==r[b]: r[a]+=1
    return 1
def a7(A):
    z=[]
    for i,h in enumerate(A,1): z.append((h,0,i))
    for i in range(1,len(A)): z.append((abs(A[i]-A[i-1]),i,i+1))
    return z
def a8(z): 
    z.sort(key=lambda x:x[0]); return z
def a9(p,r,z,n):
    c=n+1;v=0
    for w,u,vv in z:
        if a6(p,r,u,vv):
            v=w;c-=1
            if c==1:break
    return v
def b1(A):
    z=a8(a7(A))
    p=a3(len(A))
    r=a4(len(A))
    return a9(p,r,z,len(A))
def b2(d,t):
    i=1;o=[]
    for x in range(1,t+1):
        n=int(d[i]);i+=1
        A=a2(d,i,n);i+=n
        o.append(f"Case #{x}: {b1(A)}")
    return o
def b3(o): sys.stdout.write("\n".join(o))
def main():
    d=a1()
    t=int(d[0])
    b3(b2(d,t))
if __name__=="__main__":
    threading.Thread(target=main).start()

# @Copyright Somesh Raj
