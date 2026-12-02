D = lambda p: sum(map(lambda i, j: (j - i) % 6 or 6, [0] + p, p))
P = ["roygbv".index(w) for w in open("i.txt").read().strip()]
p1, p2 = D(P), D(sorted(P, key=lambda j: (6 -j) % 6))

print(p1, p2)
