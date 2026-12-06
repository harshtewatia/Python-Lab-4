import pandas as pd
rows = [input().split() for _ in range(int(input()))]
df = pd.DataFrame(rows, columns=['category','value'])
df['value'] = pd.to_numeric(df.value, errors='coerce')
count = df.value.isna().sum()
df['value'] = df.value.fillna(df.groupby('category').value.transform('mean'))
print('Missing Values Filled:', count)
for category, value in df.groupby('category').value.mean().items():
    print(f'{category}: {value:.2f}')
df.to_csv('cleaned_data.csv', index=False)
