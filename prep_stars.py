import pandas as pd # im just looking at the csv here will delete later

# Load csv file
df = pd.read_csv("data/hyg_v44.csv", low_memory=False)
print(df.shape)
print(df.columns.to_list())
print("----------")

# drop all stars that don't have a "proper" field, this means stars with no commonly know names like pgasus
named = df.dropna(subset=["proper"])
print(named[["proper", "dist", "mag", "ci", "con"]].head(15)) # fiter by distance from us, how bright (mag), ci (color), con (constellation)
print("----------")

# Show stars only in pegasus, but only the 10 brightest
peg = df[df["con"] == "Peg"].sort_values("mag").head(10)[["proper", "mag", "dist"]]
print(peg)
print("----------")

# Stars someone can see in a "remote dark sky", generally set to a magnitude of 6.5 to 7
print((df["mag"] < 6.5).sum(),"naked-eye stars") 

# Count of stars can be seen in pegasus
peg2 = df[df["con"] == "Peg"]
print((peg2["mag"] < 6.5).sum(),"naked-eye stars in pegasus") 