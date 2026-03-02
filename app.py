import pandas as pd
import streamlit as st

# Load data
scorers_df = pd.read_csv("data/Premier_League_Top_Scorers.csv")
assisters_df = pd.read_csv("data/Premier_League_Top_Assisters.csv")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select an option",
    ["Top Scorers", "Top Assisters", "Player Goals Table", "Player Assists Table"]
)

# Menu logic
if menu == "Top Scorers":
    st.subheader("🏆 Season Top Goalscorer")
    top = scorers_df.loc[scorers_df["Goals"].idxmax()]
    st.write(f"{top['Player']} with {top['Goals']} goals")

    st.subheader("All Players")
    st.dataframe(scorers_df[["Player", "Goals"]])

    st.bar_chart(scorers_df.set_index("Player")["Goals"])

elif menu == "Top Assisters":
    st.subheader("🎯 Season Top Assister")
    top = assisters_df.loc[assisters_df["Assists"].idxmax()]
    st.write(f"{top['Player']} with {top['Assists']} assists")

    st.subheader("All Players")
    st.dataframe(assisters_df[["Player", "Assists"]])

    st.bar_chart(assisters_df.set_index("Player")["Assists"])

elif menu == "Player Goals Table":
    st.subheader("Player Goals Table")
    st.dataframe(scorers_df[["Player", "Goals"]].sort_values(by="Goals", ascending=False))

elif menu == "Player Assists Table":
    st.subheader("Player Assists Table")
    st.dataframe(assisters_df[["Player", "Assists"]].sort_values(by="Assists", ascending=False))
