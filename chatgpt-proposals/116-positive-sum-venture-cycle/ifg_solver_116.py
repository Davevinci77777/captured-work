import numpy as np

def compute_ifg_distance_matrix(cost_matrix):
    n = cost_matrix.shape[0]
    D = np.copy(cost_matrix)
    np.fill_diagonal(D, 0.0)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i, k] + D[k, j] < D[i, j]:
                    D[i, j] = D[i, k] + D[k, j]
    return D

inf = float('inf')
adjacency_costs = np.array([
    [0.0, 1.0, 2.0, inf],
    [inf, 0.0, inf, 0.5],
    [1.5, inf, 0.0, 1.0],
    [inf, inf, inf, 0.0]
], dtype=float)

D_I = compute_ifg_distance_matrix(adjacency_costs)
print("Computed IFG Distance Matrix D_I:")
print(D_I)
