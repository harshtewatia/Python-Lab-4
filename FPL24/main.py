import pandas as pd
from decimal import Decimal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
rows = []
for _ in range(int(input())):
    product, category, quantity, price = input().split()
    rows.append((product, category, int(quantity), Decimal(price)))
df = pd.DataFrame(rows, columns=['product','category','quantity','price'])
df['revenue'] = df.quantity * df.price
products = df.groupby('product', sort=True).revenue.sum()
top = max(products.index, key=lambda p: products[p])
categories = df.groupby('category', sort=True).revenue.sum()
print(f'Total Revenue: {df.revenue.sum():.2f}')
print(f'Top Product: {top} {products[top]:.2f}')
for category, revenue in categories.items():
    print(f'{category}: {revenue:.2f}')
categories.map(lambda x: f'{x:.2f}').to_csv('category_report.csv', header=['revenue'])
plt.figure(figsize=(8,4))
sns.barplot(x=categories.index.tolist(), y=[float(x) for x in categories], saturation=1)
plt.title('Category Revenue'); plt.xlabel('Category'); plt.ylabel('Revenue')
plt.tight_layout(); plt.savefig('category_sales.png'); plt.close()
