import pandas as pd 

#Нужные команды - df.head(), df.columns, pd.to_numeric(), str.split(), explode(), groupby(), mean(), sort_values()

data = pd.read_csv(r"C:\Users\Мимино\GitHub Projects\седьмое задание\anime-dataset-2023.csv")

print(data.head())

data = data[["Genres", "Score"]]
data["Score"] = pd.to_numeric(data["Score"], errors='coerce')
data["Genres"] = data["Genres"].str.split(",")
data = data.explode("Genres")
data["Genres"] = data["Genres"].str.strip()

data = data[data["Genres"] != "UNKNOWN"]
result = data.groupby("Genres")["Score"].mean()
print(result)