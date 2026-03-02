import pandas as pd

class Visualizer:

    @staticmethod
    def ascii_bar_chart_goals(csv_path, scale=1):
        df = pd.read_csv(csv_path)

        avg_goals_df = (
            df.groupby("Team", as_index=False)["Total_Goals"]
              .mean()
              .sort_values(by="Total_Goals")
        )
        print("Total goals scored by team: ")
        for _, row in avg_goals_df.iterrows():
            bar = "█" * int(row["Total_Goals"] * scale)
            print(f"{row['Team']:20} | {bar} ({row['Total_Goals']:.2f})")
    
    def ascii_bar_chart_assists(csv_path, scale=1):
        df = pd.read_csv(csv_path)

        avg_goals_df = (
            df.groupby("Team", as_index=False)["Total_Assists"]
              .mean()
              .sort_values(by="Total_Assists")
        )
        print("Total assists by team: ")
        for _, row in avg_goals_df.iterrows():
            bar = "█" * int(row["Total_Assists"] * scale)
            print(f"{row['Team']:20} | {bar} ({row['Total_Assists']:.2f})")
