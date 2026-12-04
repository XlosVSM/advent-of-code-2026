import math
import pandas as pd

df = pd.read_csv('input.csv')
least_common_ids = [item[0] for item in df.value_counts().tail(3).index]
output = math.prod(least_common_ids)

print(output)
