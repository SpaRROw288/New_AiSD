import sys

def main():
    s = sys.stdin.readline().strip()
    
    if not s:
        return
        
    n = len(s)
    pi = [0] * n

    pi_local = pi
    s_local = s

    for i in range(1, n):
        curr = pi_local[i - 1]
        
        while curr > 0 and s_local[i] != s_local[curr]:
            curr = pi_local[curr - 1]
            
        if s_local[i] == s_local[curr]:
            curr += 1
            
        pi_local[i] = curr

    sys.stdout.write(" ".join(map(str, pi)) + "\n")

if __name__ == '__main__':
    main()