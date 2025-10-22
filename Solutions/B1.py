''' Author - Somesh Raj, Created on 18-10-2025 '''

# Logic : constructs the required sequence based on given parameters. (Constructive Sequence Generation)

import sys

def a1():
    return sys.stdin.read().split()

def a2(d, i):
    return int(d[i]), int(d[i+1]), int(d[i+2])

def a3(N, B):
    return [1]*N + [B] + [1]*(N-1)

def a4(tc, seq):
    return f"Case #{tc}: " + " ".join(map(str, seq))

def a5(data, t):
    i = 1
    o = []
    for tc in range(1, t+1):
        N, A, B = a2(data, i)
        i += 3
        seq = a3(N, B)
        o.append(a4(tc, seq))
    return o

def main():
    d = a1()
    t = int(d[0])
    o = a5(d, t)
    print("\n".join(o))

if __name__ == "__main__":
    main()


# @Copyright Somesh Raj
