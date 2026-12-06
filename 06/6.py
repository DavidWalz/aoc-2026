# %%
import networkx as nx
import numpy as np

with open("input.txt") as fin:
    conns = fin.read().splitlines()

# %%
# Build graph from the connections
G = nx.Graph()
for conn in conns:
    a, bs = conn.split("-")
    bs = bs.split(",")
    G.add_node(int(a))
    for b in bs:
        G.add_node(int(b))
        G.add_edge(int(a), int(b))


# %%
# Part 1: find the center node
# Successively remove all nodes with less than 4 edges
# The last remaining nodes is the center one
Gp = G.copy()
while len(Gp) > 1:
    remove = [node for node, degree in Gp.degree() if degree < 4]
    Gp.remove_nodes_from(remove)

print(Gp.nodes)

# %%
# Part 2: Recover the grid
# Pick one corner and find its neighbor and diagonal corners
corners = [node for node, degree in G.degree() if degree == 2]
c0 = corners[0]
dists = {c: nx.shortest_path_length(G, c0, c) for c in corners[1:]}
neighbors = [c for c, d in dists.items() if d == 40]
diagonal = [c for c, d in dists.items() if d == 80]
c1, c2 = neighbors
c3 = diagonal[0]

# Create the left and right columns of the matrix
n = 41
M = np.zeros((n, n))
M[:, 0] = nx.shortest_path(G, c0, c1)
M[:, n - 1] = nx.shortest_path(G, c2, c3)

# Now fill every row
for i in range(n):
    M[i, :] = nx.shortest_path(G, M[i, 0], M[i, n - 1])


# %%
# Now recover the orientation and translation
val1, coords1 = 1, (47, 30)
val2, coords2 = 2, (29, 59)
val3, coords3 = 3, (56, 35)
target = 2026


def find_val(M, val):
    c = (M == val).sum(axis=0).argmax()
    r = (M == val).sum(axis=1).argmax()
    return r, c


def check_with_translation(M):
    _coords1 = find_val(M, val1)
    _coords2 = find_val(M, val2)
    _coords3 = find_val(M, val3)

    off0 = coords1[0] - _coords1[0]
    off1 = coords1[1] - _coords1[1]

    # check the other 2 points
    b20 = _coords2[0] + off0 == coords2[0]
    b21 = _coords2[1] + off1 == coords2[1]
    b30 = _coords3[0] + off0 == coords3[0]
    b31 = _coords3[1] + off1 == coords3[1]

    # if all checks out, return the target coordinates
    if b20 & b21 & b30 & b31:
        r, c = find_val(M, target)
        print(r + off0, c + off1)


for i in range(4):
    _M = np.rot90(M, k=i)
    check_with_translation(_M)

    _M = np.rot90(np.fliplr(M), k=i)
    check_with_translation(_M)

    _M = np.rot90(np.flipud(M), k=i)
    check_with_translation(_M)

    _M = np.rot90(np.fliplr(np.flipud(M)), k=i)
    check_with_translation(_M)

# %%
