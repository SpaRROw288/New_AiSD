def build_counters(s):
    cnt = {}
    for ch in s:
        cnt[ch] = cnt.get(ch,0) + 1
    return cnt


def is_anogr(a,b):
    return  build_counters(a) == build_counters(b)




n = input()
k = input()

print('YES' if is_anogr(n,k) else 'NO')