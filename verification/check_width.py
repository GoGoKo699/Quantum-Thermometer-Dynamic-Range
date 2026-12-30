from math import exp, floor, log
for L in [1, 3.2, 50]:
    for n in (1, 5, 200):
        for w in (.001, .8, 4, 16, 500):
            A = L if w >= 16 else max(0, L-log(32/w))
            if A < 1:
                continue
            m = min(n, floor(L*w/8) if w >= 16 else floor(A))
            assert sum(exp(j*A/m-L) for j in range(1,m+1)) <= w
            if w >= 16:
                assert L/m <= max(L/n,16/w)
print('Width and mesh checks passed')
