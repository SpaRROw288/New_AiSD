from math import sqrt


def f(c):
    left, right = 0, max(1.0, c)

    for _ in range(100):
        md = (left + right) / 2
        if md * md + sqrt(md) < c:
            left = md
        else:
            right = md 
    return (left + right) / 2


c = float(input())

print(f"{f(c):.10f}")