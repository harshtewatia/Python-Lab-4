import pandas as pd
rows = []
for _ in range(int(input())):
    name, *values = input().split()
    rows.append([name] + list(map(float, values)))
subjects = ['mark1','mark2','mark3']
df = pd.DataFrame(rows, columns=['name']+subjects+['attendance'])
df['average'] = df[subjects].mean(axis=1)
passed = (df[subjects] >= 40).all(axis=1) & (df.attendance >= 75)
df['result'] = passed.map({True:'Pass',False:'Fail'})
for row in df.itertuples():
    print(f'{row.name}: {row.average:.2f}')
print(f'Class Average: {df["average"].mean():.2f}')
top = df.loc[df["average"].idxmax()]
print(f'Topper: {top["name"]} {top["average"]:.2f}')
print('Pass Count:', passed.sum())
print('Failed Students:', ', '.join(df.loc[~passed,'name']) or 'None')
df.to_csv('student_report.csv', index=False, float_format='%.2f')
