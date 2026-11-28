import pandas as pd
df=pd.read_csv('day 6\csv\maeks.csv')
#Average of maths
avg_maths=df['Maths'].mean()
print("Average marks of maths:",avg_maths)
#topper in maths
topper_index=df['Maths'].idxmax()
topper=df.loc[topper_index]
print("\nTopper of class")
print("Topper name:",topper['Student'])
print("Maths Marks:",topper['Maths'])