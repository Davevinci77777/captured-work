import sys
sys.setrecursionlimit(100000)
exec(open('/home/hatch/workspace/copilot-chats/chatgpt-capture/code/r1_001_graph_check_100.py').read().split('print("displayed edge count')[0])

N = 28
E = set()
for line in edges_txt.strip().splitlines():
    a, rest = line.split(":")
    for b in rest.split(","):
        E.add((int(a), int(b)))
adj = {v: set() for v in range(N)}
for (u, v) in E:
    adj[u].add(v); adj[v].add(u)
print("edge count (this side):", len(E))

# Claim 1: vertices 10..27 form K18
S = list(range(10, 28))
missing = [(i, j) for x, i in enumerate(S) for j in S[x+1:] if j not in adj[i]]
print("K18 on 10..27:", len(missing) == 0, "| missing pairs:", len(missing), missing[:10])

# Claim 2: the 18-coloring from 101 Exchange 4
C18 = [4,9,5,3,1,5,12,14,15,16,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17]
bad = [(u, v) for (u, v) in E if C18[u] == C18[v]]
print("101's 18-coloring proper on displayed graph:", len(bad) == 0, "| monochromatic edges:", len(bad), bad[:10])

# True chromatic number: DSATUR exact solver
def dsatur_k(adj, k):
    N = len(adj)
    color = [-1]*N
    sat = [set() for _ in range(N)]
    deg = [len(adj[v]) for v in range(N)]
    nodes = [0]
    def pick():
        best, bestkey = -1, None
        for v in range(N):
            if color[v] == -1:
                key = (len(sat[v]), deg[v])
                if bestkey is None or key > bestkey:
                    best, bestkey = v, key
        return best
    def bt(colored):
        nodes[0] += 1
        if colored == N: return True
        v = pick()
        forbidden = sat[v]
        for c in range(k):
            if c not in forbidden:
                changed = []
                color[v] = c
                for u in adj[v]:
                    if color[u] == -1 and c not in sat[u]:
                        sat[u].add(c); changed.append(u)
                if bt(colored + 1): return True
                for u in changed: sat[u].discard(c)
                color[v] = -1
        return False
    ok = bt(0)
    return ok, (list(color) if ok else None), nodes[0]

ok17, col17, n17 = dsatur_k(adj, 17)
print("17-colorable:", ok17, "| DSATUR nodes:", n17)
if ok17:
    bad17 = [(u, v) for (u, v) in E if col17[u] == col17[v]]
    print("found 17-coloring proper:", len(bad17) == 0, "| coloring:", col17)
else:
    ok18, col18, n18 = dsatur_k(adj, 18)
    print("18-colorable:", ok18, "| DSATUR nodes:", n18)
