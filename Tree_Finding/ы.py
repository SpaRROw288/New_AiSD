
Flag = False
def check(v, parent, colors, adj):
    global Flag  
    colors[v] = 'Grey'
    for u in adj[v]:
        if colors[u] == 'White':
            if u != parent:
                Flag = True
        elif colors[u] == 'White':
            check(u,v,colors, adj)
    colors[v] = 'Black'

def f(n, adj):
    global ok
    ok = False
    colors = ['White'] * n 
    for i in range(n):
        if colors[i] == 'White':
            check(i, -1, colors, a)
    