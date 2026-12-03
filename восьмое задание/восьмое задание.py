import pandas as pd

data = pd.read_csv(r"C:\Users\Мимино\GitHub Projects\седьмое задание\anime-dataset-2023.csv")
data = data[["anime_id", "Name", "Score"]]

data["Score"] = pd.to_numeric(data["Score"], errors="coerce")
data = data.dropna(subset=["Score"])

data["Name"] = data["Name"].str.lower()
data["Name"] = data["Name"].str.replace(r"[^\w\s]", " ", regex = True)
data["Name"] = data["Name"].str.split()

data = data.explode("Name")

data = data.drop_duplicates(subset=["anime_id", "Name"])

result = data.groupby("Name")["Score"].agg(["mean", "count"])

result = result[result["count"] >= 20]
result = result.sort_values("mean", ascending=False)

print(result.head(20))