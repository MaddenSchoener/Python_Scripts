import numpy as np
import pandas as pd

bruh_matrix = np.array([
[0,	0.2,	0.6],
[1,	-0.4,	0.9],
[2,	-1,	1.2],
[3,	-1.6,	1.5],
[4,	-2.2,	1.8],
[5,	-2.8,	2.1],
])

df = pd.DataFrame(bruh_matrix, columns=["f1",  "f2",   "f3"])

bruh = df[["f1", "f2"]].corr()

print(bruh)
