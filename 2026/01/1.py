from collections import Counter
from math import prod

N = [int(l) for l in open("i.txt")]
C = Counter(N).most_common()
P = lambda c: prod(n for n, _ in c)
p1, p2 = P(C[3:]), P(C[-3:])

print(p1, p2)
