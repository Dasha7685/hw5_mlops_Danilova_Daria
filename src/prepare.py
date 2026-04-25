import yaml
import pandas as pd
from sklearn.model_selection import train_test_split
import os

with open("params.yaml", "r") as f:
    params = yaml.safe_load(f)

test_size = params["prepare"]["test_size"]
random_state = params["prepare"]["random_state"]

df = pd.read_csv("data/raw/data.csv")
df = df.dropna()

train_df, test_df = train_test_split(df, test_size=test_size, random_state=random_state, stratify=df["target"])

os.makedirs("data/processed", exist_ok=True)
train_df.to_csv("data/processed/train.csv", index=False)
test_df.to_csv("data/processed/test.csv", index=False)