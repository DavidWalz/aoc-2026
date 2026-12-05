# %%
import numpy as np
from scipy.signal import convolve2d

with open("input.txt") as fin:
    rows = fin.readlines()


mapping = {".": 0, "#": 1}
M = [[mapping[r] for r in row.strip("\n")] for row in rows]
M = np.array(M)


# # %%
# # Test
# M = np.array([[1, 1, 0], [1, 1, 0]])


# %%
def count_square(M):
    n_squares = 0
    nmax = M.shape[0]
    
    for n in range(2, nmax):
        square = np.zeros((n, n))
        square[0, 0] = 1
        square[0, n-1] = 1
        square[n-1, 0] = 1
        square[n-1, n-1] = 1

        matches = convolve2d(M, square, mode="valid")
        n_squares += np.sum(matches == 4)

    return n_squares


def count_squares_with_rotation(M):
    n_squares = 0
    nmax = M.shape[0]

    for n in range(2, nmax):
        for i in range(n-1):

            square = np.zeros((n, n))
            square[i, 0] = 1
            square[n-1-i, n-1] = 1
            square[n-1, i] = 1
            square[0, n-1-i] = 1

            matches = convolve2d(M, square, mode="valid")
            n_squares += np.sum(matches == 4)

    return n_squares


# %%
print(count_square(M))

# %%
print(count_squares_with_rotation(M))

# %%
