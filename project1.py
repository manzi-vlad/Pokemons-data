import pandas as pd

df = pd.read_csv("pokemon.csv", index_col = "Name")

try:
    pokemon_name = input("Enter the Name of the Pokemon type you want to search for: ")

    pokemon_stats = df.loc[pokemon_name]

    print(pokemon_stats)

except KeyError:
    print("Pokemon not found. Please check the name and try again.")    