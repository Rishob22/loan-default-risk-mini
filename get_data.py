import pandas as pd
from pathlib import Path

url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00350/default%20of%20credit%20card%20clients.xls'
df = pd.read_excel(url, header=1, sheet_name=0)  # Taiwan credit default
df = df.rename(columns={'default payment next month':'default'})

Path('data').mkdir(parents=True, exist_ok=True)
df.to_csv('data/credit.csv', index=False)

print('Shape:', df.shape)
print('Default value counts:')
print(df['default'].value_counts())
