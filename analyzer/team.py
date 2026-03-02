import pandas as pd

df = pd.read_csv("data/Premier_League_Team.csv")

class Team():
    def analyze_team():
        # Average goals per team
        avg_goals = df.groupby("Team")["Total_Goals"].mean()

        # Best attacking team
        best_team = avg_goals.idxmax()

        print("Average goals per team:")
        print(avg_goals)
        print(f"\nBest attacking team: {best_team}\n")
