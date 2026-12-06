import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
rows = []
for _ in range(int(input())):
    label, sales = input().split()
    rows.append((label, float(sales)))
df = pd.DataFrame(rows, columns=['label','sales'])
positions = list(range(len(df)))
plt.figure(figsize=(8,4))
plt.plot(positions, df.sales, marker='o')
plt.xticks(positions, df.label, rotation=45)
plt.title('Sales Trend'); plt.xlabel('Label'); plt.ylabel('Sales')
plt.tight_layout(); plt.savefig('sales_line.png'); plt.close()
plt.figure(figsize=(8,4))
sns.barplot(x=positions, y=df.sales.tolist(), saturation=1)
plt.xticks(positions, df.label, rotation=45)
plt.title('Sales by Record'); plt.xlabel('Label'); plt.ylabel('Sales')
plt.tight_layout(); plt.savefig('sales_bar.png'); plt.close()
top = df.loc[df.sales.idxmax()]
print(f'Total Sales: {df.sales.sum():.2f}')
print(f'Highest Sales: {top.label} {top.sales:.2f}')
