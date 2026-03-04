import pandas as pd

data = {
    "Name": ["Ali", "Sara", "Reza"],
    "Score": [85, 90, 78]
}

df = pd.DataFrame(data)

print("Average Score:", df["Score"].mean())
print("Highest Score:", df["Score"].max())