import pandas as pd
df = pd.read_csv('day 6\csv\products.csv')
filtered = df[df['Price'] > 5000]
print(filtered)