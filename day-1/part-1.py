import math
import pandas as pd

df = pd.read_csv('input.csv')
most_common_ids = [item[0] for item in df.value_counts().head(3).index]
output = math.prod(most_common_ids)

print(output)
