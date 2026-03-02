# Premier League Stats Analyzer (CLI Based)

A simple, entry level Python-based CLI tool that i developed because i was bored, to analyze Premier League statistics. Get insights into **team performance**, **player performance**, and **visualize stats** with interactive charts.  

Currently CLI-based, with plans for a GUI and many more improvements in future updates.

---

## Features

- **Team Performance Analysis**  
  Compare teams across metrics like average goals per team.

- **Player Performance Analysis**  
  Track top scorers, top assisters.

- **Stats Visualization**  
  Generate graphs and charts for teams to quickly see trends.

---

## Getting Started

### Prerequisites
- Python 3.8+
- Pandas
- Streamlit (optional if moving to GUI in the future)

Install dependencies:
```bash
pip install pandas streamlit
```
Running the CLI

1. Clone the repository:
```bash
git clone https://github.com/Chethiya-Bandara/Premier_League_Analysis.git
cd Premier_League_Analysis
```
2. Run the main script:
```bash
python menu.py
```
Follow the menu options:
```bash
1. Team Performance
2. Player Performance
3. Visualize Stats
0. Exit
```

Example
```bash
Select an option: 2
Top scorers:
1. Erling Haaland - 25 goals
2. Harry Kane - 21 goals
```
### Roadmap

1. Add GUI interface for easier interaction

2. Enable real-time data fetching from APIs

3. Add advanced visualizations and filters

4. Develop an ML model and integrate into the application.

### Contributing

Contributions are welcome! If you want to improve the stats analyzer, feel free to submit a pull request.
