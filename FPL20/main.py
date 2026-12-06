import pandas as pd
rows = []
for _ in range(int(input())):
    name, marks, attendance = input().split()
    rows.append((name, float(marks), float(attendance)))
df = pd.DataFrame(rows, columns=['name','marks','attendance'])
e = df[(df.marks >= 60) & (df.attendance >= 75)].sort_values(['marks','name'], ascending=[False,True])
if e.empty:
    print('No Eligible Students')
else:
    print(e.to_string(index=False))
print('Total Eligible:', len(e))
