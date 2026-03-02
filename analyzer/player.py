import pandas as pd

df = pd.read_csv("data/Premier_League_Top_Scorers.csv")
df1 = pd.read_csv("data/Premier_League_Top_Assisters.csv")

class Player():
    @staticmethod
    def Top_scorer():
        # Show player and goals
        print("Player Goals")
        print(df[["Player", "Goals"]].to_string(index=False))

        # Find top goalscorer
        top_player = df.loc[df["Goals"].idxmax()]

        print("\n🏆 Season Top Goalscorer")
        print(f"{top_player['Player']} with {top_player['Goals']} goals")

    def Top_assister():
        # Show player and assists
        print("Player Assists")
        print(df1[["Player", "Assists"]].to_string(index=False))

        # Find top goalscorer
        top_player = df1.loc[df1["Assists"].idxmax()]

        print("\n🏆 Season Top Assister")
        print(f"{top_player['Player']} with {top_player['Assists']} Assists")

    