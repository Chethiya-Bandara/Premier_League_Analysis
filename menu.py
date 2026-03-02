from analyzer.team import Team
from analyzer.player import Player
from analyzer.visualizer import Visualizer

def player_analysis():
    while True:
        print("1. Top Scorers")
        print("2. Top Assisters")
        print("0. Exit")
        choice = input("Choose: ")

        if choice == "1":
            Player.Top_scorer()
        elif choice == "2":
            Player.Top_assister()
        elif choice == "0":
            break

while True:
    print("1. Team performance")
    print("2. Player analysis")
    print("3. Visualize stats")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1":
        Team.analyze_team()
    elif choice == "2":
        player_analysis()
    elif choice == "3":
        Visualizer.ascii_bar_chart_goals("data/Premier_League_Team.csv")
        Visualizer.ascii_bar_chart_assists("data/Premier_League_Team.csv")
    elif choice == "0":
        break
