# test.py
import pandas as pd
df = pd.read_csv("data/social_media_usage.csv")
print(df.columns.tolist())
print(df.shape)
print(df.head())