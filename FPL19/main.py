import numpy as np
n = int(input())
a = np.array(list(map(int, input().split())))
print('Maximum:', a.max())
print('Minimum:', a.min())
print(f'Mean: {a.mean():.2f}')
print('Odd indices:', a[1::2].tolist())
print('After adding 5:', (a + 5).tolist())
