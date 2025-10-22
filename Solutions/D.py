''' Author: Somesh Raj — Created on 19-10-2025 '''

# Logic : Turn-Based Game Simulation with Range and Bisect Optimization


import sys, threading, bisect
rg = range

def rln(): return sys.stdin.readline()
def rint(): return int(rln())
def rstr(): return rln().strip()

class Gm:
    def __init__(self, n, s, tid):
        self.n = n
        self.s = s
        self.tid = tid
        self.A = []
        self.B = []
        self._a_lo = 0
        self._a_hi = -1
        self._b_lo = 0
        self._b_hi = -1
        self.L = 1
        self.R = n
        self.tr = 0   # turn: 0 Alice, 1 Bob
        self.last = None
        self._prep_pos()

    # 1
    def _prep_pos(self):
        self._enum_pos()
        self._set_bounds()

    # 2
    def _enum_pos(self):
        # build A and B positions (1-based)
        a = []
        b = []
        i = 1
        for ch in self.s:
            if ch == 'A':
                a.append(i)
            elif ch == 'B':
                b.append(i)
            i += 1
        self.A = a
        self.B = b

    # 3
    def _set_bounds(self):
        self._a_lo = 0
        self._a_hi = len(self.A) - 1
        self._b_lo = 0
        self._b_hi = len(self.B) - 1

    # 4
    def _in_range(self, pos):
        return pos >= self.L and pos <= self.R

    # 5
    def _canA(self):
        return (self._a_lo <= self._a_hi and
                self._in_range(self.A[self._a_lo]))

    # 6
    def _canB(self):
        return (self._b_lo <= self._b_hi and
                self._in_range(self.B[self._b_lo]))

    # 7
    def _leftmost_B(self):
        return self.B[self._b_lo]

    # 8
    def _rightmost_A(self):
        return self.A[self._a_hi]

    # 9
    def _choose_A_idx_when_B(self):
        # find first A strictly > p (leftmost B)
        p = self._leftmost_B()
        idx = bisect.bisect_right(self.A, p, self._a_lo, self._a_hi + 1)
        if idx > self._a_hi or not self._in_range(self.A[idx]):
            return self._a_lo
        return idx

    # 10
    def _choose_A_idx_no_B(self):
        return self._a_lo

    # 11
    def _choose_B_idx_when_A(self):
        # find last B strictly < p (rightmost A)
        p = self._rightmost_A()
        idx = bisect.bisect_left(self.B, p, self._b_lo, self._b_hi + 1) - 1
        if idx < self._b_lo or not self._in_range(self.B[idx]):
            return self._b_hi
        return idx

    # 12
    def _choose_B_idx_no_A(self):
        return self._b_hi

    # 13
    def _eat_A_at_idx(self, idx):
        eat = self.A[idx]
        self.last = 'Alice'
        self._cut_prefix(eat)
        self._adv_after_prefix_cut()
        return eat

    # 14
    def _eat_B_at_idx(self, idx):
        eat = self.B[idx]
        self.last = 'Bob'
        self._cut_suffix(eat)
        self._rewind_after_suffix_cut()
        return eat

    # 15
    def _cut_prefix(self, eat):
        self.L = eat + 1

    # 16
    def _cut_suffix(self, eat):
        self.R = eat - 1

    # 17
    def _adv_after_prefix_cut(self):
        # advance a_lo and b_lo to first pos >= L
        self._a_lo = bisect.bisect_left(self.A, self.L, self._a_lo, self._a_hi + 1)
        self._b_lo = bisect.bisect_left(self.B, self.L, self._b_lo, self._b_hi + 1)

    # 18
    def _rewind_after_suffix_cut(self):
        # move a_hi and b_hi to last pos <= R
        self._a_hi = bisect.bisect_right(self.A, self.R, self._a_lo, self._a_hi + 1) - 1
        self._b_hi = bisect.bisect_right(self.B, self.R, self._b_lo, self._b_hi + 1) - 1

    # 19
    def _alice_turn(self):
        if self._canA():
            if self._canB():
                idx = self._choose_A_idx_when_B()
            else:
                idx = self._choose_A_idx_no_B()
            self._eat_A_at_idx(idx)
        self.tr = 1

    # 20
    def _bob_turn(self):
        if self._canB():
            if self._canA():
                idx = self._choose_B_idx_when_A()
            else:
                idx = self._choose_B_idx_no_A()
            self._eat_B_at_idx(idx)
        self.tr = 0

    # 21
    def _no_moves_left(self):
        return (not self._canA()) and (not self._canB())

    # 22
    def _loop_once(self):
        if self.tr == 0:
            self._alice_turn()
        else:
            self._bob_turn()

    # 23
    def play(self):
        # play until no moves
        while True:
            if self._no_moves_left():
                break
            self._loop_once()
        return self.last

# 24
def mk_game(n, s, tid):    
    return Gm(n, s, tid)

# 25
def run_one(gm):
    return gm.play()

# 26
def outp(tid, res):
    print(f"Case #{tid}: {res}")

# 27
def proc_case(tid):
    n = rint()
    s = rstr()
    gm = mk_game(n, s, tid)
    res = run_one(gm)
    outp(tid, res)

# 28
def loop_all(t):
    for i in rg(1, t+1):
        proc_case(i)

# 29
def main():
    t = rint()
    loop_all(t)

# 30
def start_thread():
    threading.Thread(target=main).start()

# 31 (entry)
if __name__ == "__main__":
    start_thread()

# @Copyright Somesh Raj