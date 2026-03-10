🏎️ F1 360° Analytics — Formula 1 Data Analytics Pipeline\
A full end-to-end Formula 1 data analytics project covering the entire 2023 F1 Season — from raw telemetry data collection to machine learning race predictions and an interactive Streamlit dashboard.

📊 Project Overview
This project analyzes 24,422 laps across all 22 races of the 2023 Formula 1 World Championship using real telemetry data from the FastF1 API.
What's Inside:

🧹 Automated Data Pipeline — Fetches and caches entire F1 seasons via FastF1
📊 Driver Performance Analysis — Lap time comparisons, consistency metrics, head-to-head battles
🔄 Pit Stop Strategy Analysis — 1-stop vs 2-stop strategies, fastest pit crews
🗺️ Telemetry Visualization — Speed, throttle & braking maps on actual circuit layouts
🤖 ML Race Predictor — XGBoost model predicting finishing positions
🖥️ Interactive Dashboard — Full Streamlit web app combining all analysis


🗂️ Project Structure
f1-360-analytics/
│
├── 📁 notebooks/
│   ├── 01_data_collection.ipynb       # Fetch all 22 races via FastF1
│   ├── 02_driver_analysis.ipynb       # Lap times, consistency, comparisons
│   ├── 03_pit_stop_strategy.ipynb     # Pit stop analysis & strategy
│   ├── 04_telemetry_analysis.ipynb    # Speed maps & telemetry traces
│   └── 05_race_predictor_ml.ipynb     # XGBoost race outcome predictor
│
├── 📁 src/
│   ├── data_pipeline.py               # ETL scripts
│   ├── feature_engineering.py         # Feature creation for ML
│   └── model.py                       # ML model training
│
├── 📁 dashboard/
│   └── app.py                         # Streamlit interactive dashboard
│
├── 📁 visuals/                        # Saved charts and plots
├── requirements.txt
└── README.md

🔬 Notebooks Breakdown
📓 01 — Data Collection

Fetches all 22 races from the 2023 F1 season using the FastF1 API
Collects 24,422 laps with 34 columns of data per lap
Saves cleaned dataset to data/processed/f1_2023_full_season.csv

📓 02 — Driver Performance Analysis

Average and best lap times per driver across the season
Consistency analysis using standard deviation of lap times
Head-to-head comparison: Verstappen vs Hamilton vs Leclerc

📓 03 — Pit Stop Strategy

Total pit stops per driver across the full season
Races ranked by strategic complexity (most pit stops)
1-stop vs 2-stop vs 3-stop strategy breakdown per driver

📓 04 — Telemetry Analysis

Speed, throttle and brake traces comparing two drivers on any circuit
Color-coded speed maps plotted on actual circuit layout (using GPS coordinates)
Identifies exactly where drivers gain or lose time on track

📓 05 — Race Predictor (ML)

Feature engineering from lap data (avg speed, consistency, pit stops, etc.)
XGBoost Regressor trained on 2023 season data
Predicts finishing position with Mean Absolute Error evaluation
Generates hypothetical championship standings from model predictions


🛠️ Tech Stack
ToolPurposeFastF1Official F1 telemetry & timing dataPandas / NumPyData processing & feature engineeringMatplotlib / Seaborn / PlotlyData visualizationScikit-learnML preprocessing & evaluationXGBoostRace outcome prediction modelStreamlitInteractive web dashboard

🚀 Getting Started
1. Clone the repository
bashgit clone https://github.com/Diyasadineni/f1-360-analytics.git
cd f1-360-analytics
2. Install dependencies
bashpip install -r requirements.txt

Mac users: XGBoost requires OpenMP. Install it with:
bashbrew install libomp

3. Run the data collection notebook
Open notebooks/01_data_collection.ipynb and run all cells.

⚠️ First run downloads ~500MB of F1 data. Subsequent runs use local cache and take only 2-3 minutes.

4. Run all notebooks in order
01 → 02 → 03 → 04 → 05
5. Launch the dashboard
bashpython3 -m streamlit run dashboard/app.py
Open your browser at http://localhost:8501 🌐

📈 Key Findings

Max Verstappen had the lowest average lap time (89.05s) among all full-season drivers in 2023
Dutch GP (Zandvoort) had the highest pit stop count (100+) — Zandvoort is extremely tough on tires
2-stop strategy was the dominant meta in 2023, used by almost every driver in most races
The ML model predicted Verstappen as P2 overall (averaging across full season including bad starts)
Monza telemetry reveals cars hitting 320+ km/h on the main straight with massive braking zones at the chicanes


🖥️ Dashboard Preview
The Streamlit dashboard includes 4 interactive pages:
PageFeatures🏠 OverviewSeason KPIs, avg lap time chart, race calendar👤 Driver AnalysisMulti-driver comparison, stats table🔄 Pit Stop StrategyCharts + per-driver race strategy breakdown🗺️ TelemetryLive driver vs driver speed/throttle/brake comparison

📦 Requirements
fastf1
pandas
numpy
matplotlib
seaborn
plotly
scikit-learn
xgboost
streamlit
jupyter
Install all at once:
bashpip install fastf1 pandas numpy matplotlib seaborn plotly scikit-learn xgboost streamlit jupyter

📁 Data
Raw telemetry data is not included in this repository (500MB+). Run 01_data_collection.ipynb to automatically download and cache it locally via the FastF1 API.
Dataset stats:

Season: 2023 Formula 1 World Championship
Races: 22 Grand Prix events
Drivers: 22 drivers
Total laps: 24,422
Columns: 34 features per lap


🤝 Contributing
Pull requests are welcome! If you'd like to extend this project:

Add 2024 season data
Improve the ML model with more features
Add qualifying & sprint race analysis
Deploy the Streamlit app to the cloud


📄 License
This project is licensed under the MIT License.

🙏 Acknowledgements

FastF1 — Amazing library for F1 data
Ergast API — Historical F1 data
Formula 1 — For making this data available


Built with ❤️ and lots of ☕ by Diyasadineni
