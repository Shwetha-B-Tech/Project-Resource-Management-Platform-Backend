# import numpy as np
# #loss
# x=10
# lr = 0.1
# for i in range(10):
#     grad = 2* (x-3)
#
#     #update x using g d
#     x=x-lr*grad
#     print(f"Step {i}: {grad}")

import pandas as pd
import numpy as np

# Create DataFrame from dict
df = pd.DataFrame({
    'user_id': [1001, 1002, 1003, 1004],
    'age': [25, np.nan, 34, 28],
    'spend_30d': [120.5, 0.0, 450.2, 88.3],
    'plan': ['free', 'paid', 'paid', 'free'],
    'churn': [0, 0, 1, 0],
})

# Inspect immediately - always do this after loading
print(df.dtypes)
print(df.shape)           # (4, 5)
print(df.describe())      # summary stats for numeric columns
print(df.info())          # dtypes + null counts + memory usage

# Selecting columns
ages = df['age']             # Series
subset = df[['age', 'plan']] # DataFrame

# Conditional selection
high_spend = df[df['spend_30d'] > 100]
paid_users = df.query("plan == 'paid' and churn == 0")

# .loc (label-based) vs .iloc (position-based)
row0 = df.loc[0, 'age']          # value at row-label 0, column 'age'
row0_idx = df.iloc[0, 1]         # value at row 0, column 1 (position)