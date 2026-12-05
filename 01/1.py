# %%
import numpy as np
import pandas as pd


# %%
df = pd.read_csv("input.txt", header=None)[0]
counts = df.value_counts()
print(counts.head(3))

# %%
# part 1
print("---")
print(np.prod(counts.head(3).index))

# %%
# part 2
print("---")
print(np.prod(counts[::-1].head(3).index))

# %%
