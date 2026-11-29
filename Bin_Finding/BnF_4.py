def f(x, a, b, c, d):
    return a * pow(x, 3) + b * pow(x, 2) + c*x + d

def bn(a, b, c, d):
    left, right = -10**(4), 10**4
    for _ in range(100):
        md = (left + right) / 2
        if f(md, a, b, c, d) * f(left, a, b, c, d) > 0:
            left = md
        else:
            right = md
    return (left + right) / 2

a, b, c, d = map(int, input().split())
print(f"{bn(a, b, c, d):.10f}")