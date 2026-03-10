import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import fastf1
import fastf1.plotting
import os
import warnings
warnings.filterwarnings('ignore')

# -----------------------------------------------
# BASE PATH — works on your Mac
# -----------------------------------------------
BASE_PATH = '/Users/admin/f1-360-analytics'

# -----------------------------------------------
# PAGE CONFIG
# -----------------------------------------------
st.set_page_config(
    page_title="F1 360° Analytics",
    page_icon="🏎️",
    layout="wide"
)

# -----------------------------------------------
# CACHE DATA LOADING
# -----------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv(f'{BASE_PATH}/data/processed/f1_2023_full_season.csv')
    df['LapTimeSeconds'] = pd.to_timedelta(df['LapTime']).dt.total_seconds()
    clean_df = df[
        (df['LapTimeSeconds'] > 60) &
        (df['LapTimeSeconds'] < 200) &
        (df['PitOutTime'].isna()) &
        (df['PitInTime'].isna())
    ].copy()
    return df, clean_df

df, clean_df = load_data()

# -----------------------------------------------
# SIDEBAR
# -----------------------------------------------
st.sidebar.image(
    "https://upload.wikimedia.org/wikipedia/commons/3/33/F1.svg",
    width=200
)
st.sidebar.title("🏎️ F1 360° Analytics")
st.sidebar.markdown("**2023 Season Dashboard**")
st.sidebar.markdown("---")

page = st.sidebar.radio("📊 Navigate", [
    "🏠 Overview",
    "👤 Driver Analysis",
    "🔄 Pit Stop Strategy",
    "🗺️ Telemetry",
])

st.sidebar.markdown("---")
st.sidebar.markdown("Built with ❤️ using FastF1 & Streamlit")

# -----------------------------------------------
# PAGE 1 — OVERVIEW
# -----------------------------------------------
if page == "🏠 Overview":
    st.title("🏎️ F1 2023 — Season Overview")
    st.markdown("### Complete analysis of the 2023 Formula 1 World Championship")

    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🏁 Total Races", "22")
    col2.metric("👤 Drivers", str(clean_df['Driver'].nunique()))
    col3.metric("🔄 Total Laps", f"{len(clean_df):,}")
    col4.metric("🏆 Champion", "VER")

    st.markdown("---")

    # Average lap time per driver
    st.subheader("⚡ Average Lap Time Per Driver")
    avg_lap = clean_df.groupby('Driver')['LapTimeSeconds'].mean().sort_values()
    fig, ax = plt.subplots(figsize=(14, 6))
    colors = ['gold' if i == 0 else 'tomato' if i == 1
              else 'silver' if i == 2 else 'steelblue'
              for i in range(len(avg_lap))]
    ax.barh(avg_lap.index, avg_lap.values, color=colors)
    ax.set_xlabel('Average Lap Time (seconds)')
    ax.set_title('Average Lap Time Per Driver — 2023 Season')
    ax.set_facecolor('#0e1117')
    fig.patch.set_facecolor('#0e1117')
    ax.tick_params(colors='white')
    ax.xaxis.label.set_color('white')
    ax.title.set_color('white')
    st.pyplot(fig)

    st.markdown("---")

    # Race calendar
    st.subheader("🗓️ 2023 Race Calendar")
    races = clean_df['RaceName'].unique()
    race_df = pd.DataFrame({
        'Round': range(1, len(races)+1),
        'Race': races
    })
    st.dataframe(race_df, use_container_width=True)

# -----------------------------------------------
# PAGE 2 — DRIVER ANALYSIS
# -----------------------------------------------
elif page == "👤 Driver Analysis":
    st.title("👤 Driver Performance Analysis")

    drivers = sorted(clean_df['Driver'].unique())
    selected_drivers = st.multiselect(
        "Select Drivers to Compare",
        drivers,
        default=['VER', 'HAM', 'LEC']
    )

    if selected_drivers:
        st.subheader("📈 Lap Time Across Season")
        fig, ax = plt.subplots(figsize=(14, 6))
        colors_list = plt.cm.tab10(np.linspace(0, 1, len(selected_drivers)))

        for driver, color in zip(selected_drivers, colors_list):
            data = clean_df[clean_df['Driver'] == driver]
            lap_by_race = data.groupby('RaceName')['LapTimeSeconds'].mean()
            ax.plot(range(len(lap_by_race)), lap_by_race.values,
                    marker='o', label=driver, color=color, linewidth=2)

        ax.set_xticks(range(22))
        ax.set_xticklabels(
            [r[:6] for r in clean_df['RaceName'].unique()],
            rotation=45, ha='right', fontsize=8)
        ax.set_ylabel('Avg Lap Time (seconds)')
        ax.set_title('Driver Lap Time Comparison Across 2023 Season')
        ax.legend()
        ax.grid(alpha=0.3)
        st.pyplot(fig)

        st.markdown("---")

        st.subheader("📊 Driver Statistics")
        stats = clean_df[clean_df['Driver'].isin(selected_drivers)].groupby('Driver').agg(
            Avg_Lap_Time = ('LapTimeSeconds', 'mean'),
            Best_Lap     = ('LapTimeSeconds', 'min'),
            Consistency  = ('LapTimeSeconds', 'std'),
            Total_Laps   = ('LapNumber', 'count')
        ).round(2)
        st.dataframe(stats, use_container_width=True)

# -----------------------------------------------
# PAGE 3 — PIT STOP STRATEGY
# -----------------------------------------------
elif page == "🔄 Pit Stop Strategy":
    st.title("🔄 Pit Stop Strategy Analysis")

    pit_laps = df[df['PitInTime'].notna()].copy()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🔢 Total Pit Stops Per Driver")
        pit_counts = pit_laps.groupby('Driver').size().sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.bar(pit_counts.index, pit_counts.values, color='steelblue')
        ax.set_xticklabels(pit_counts.index, rotation=45, ha='right')
        ax.set_ylabel('Total Pit Stops')
        ax.set_title('Pit Stops Per Driver')
        st.pyplot(fig)

    with col2:
        st.subheader("🏁 Pit Stops Per Race")
        pit_per_race = pit_laps.groupby('RaceName').size().sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.bar(range(len(pit_per_race)), pit_per_race.values, color='tomato')
        ax.set_xticks(range(len(pit_per_race)))
        ax.set_xticklabels([r[:8] for r in pit_per_race.index],
                           rotation=45, ha='right', fontsize=7)
        ax.set_ylabel('Total Pit Stops')
        ax.set_title('Pit Stops Per Race')
        st.pyplot(fig)

    st.markdown("---")

    st.subheader("🎯 Race Strategy — Select a Driver")
    driver = st.selectbox("Choose Driver", sorted(df['Driver'].unique()))
    driver_pits = pit_laps[pit_laps['Driver'] == driver]
    stops_per_race = driver_pits.groupby('RaceName').size().reset_index()
    stops_per_race.columns = ['Race', 'Pit Stops']
    stops_per_race['Strategy'] = stops_per_race['Pit Stops'].apply(
        lambda x: '1-Stop 🟢' if x == 1 else '2-Stop 🔴' if x == 2 else '3+-Stop 🔵'
    )
    st.dataframe(stops_per_race, use_container_width=True)

# -----------------------------------------------
# PAGE 4 — TELEMETRY
# -----------------------------------------------
elif page == "🗺️ Telemetry":
    st.title("🗺️ Telemetry Analysis")
    st.markdown("Compare car speed, throttle & braking for any race!")

    col1, col2 = st.columns(2)
    with col1:
        year = st.selectbox("Year", [2023, 2022, 2021])
    with col2:
        race = st.selectbox("Race", [
            'Bahrain', 'Saudi Arabia', 'Australia', 'Monaco',
            'Silverstone', 'Monza', 'Spa', 'Abu Dhabi'
        ])

    col3, col4 = st.columns(2)
    with col3:
        driver1 = st.selectbox("Driver 1", ['VER', 'HAM', 'LEC', 'SAI', 'NOR', 'PER'])
    with col4:
        driver2 = st.selectbox("Driver 2", ['HAM', 'VER', 'LEC', 'SAI', 'NOR', 'PER'])

    if st.button("🚀 Load Telemetry"):
        with st.spinner("Loading telemetry data... this may take a minute ⏳"):
            try:
                fastf1.Cache.enable_cache(f'{BASE_PATH}/data/raw')
                session = fastf1.get_session(year, race, 'Q')
                session.load()

                lap1 = session.laps.pick_driver(driver1).pick_fastest()
                lap2 = session.laps.pick_driver(driver2).pick_fastest()
                tel1 = lap1.get_telemetry().add_distance()
                tel2 = lap2.get_telemetry().add_distance()

                fig, axes = plt.subplots(3, 1, figsize=(14, 10))
                fig.suptitle(f'{driver1} vs {driver2} — {race} {year} Qualifying',
                             fontsize=14, fontweight='bold')

                axes[0].plot(tel1['Distance'], tel1['Speed'],
                             color='#3671C6', label=driver1)
                axes[0].plot(tel2['Distance'], tel2['Speed'],
                             color='#E8002D', label=driver2, linestyle='--')
                axes[0].set_ylabel('Speed (km/h)')
                axes[0].legend()
                axes[0].grid(alpha=0.3)

                axes[1].plot(tel1['Distance'], tel1['Throttle'],
                             color='#3671C6', label=driver1)
                axes[1].plot(tel2['Distance'], tel2['Throttle'],
                             color='#E8002D', label=driver2, linestyle='--')
                axes[1].set_ylabel('Throttle (%)')
                axes[1].legend()
                axes[1].grid(alpha=0.3)

                axes[2].plot(tel1['Distance'], tel1['Brake'],
                             color='#3671C6', label=driver1)
                axes[2].plot(tel2['Distance'], tel2['Brake'],
                             color='#E8002D', label=driver2, linestyle='--')
                axes[2].set_ylabel('Brake')
                axes[2].set_xlabel('Distance (m)')
                axes[2].legend()
                axes[2].grid(alpha=0.3)

                st.pyplot(fig)

                # Speed map
                st.subheader(f"🗺️ {driver1} Speed Map")
                x = tel1['X'].values
                y = tel1['Y'].values
                speed = tel1['Speed'].values
                points = np.array([x, y]).T.reshape(-1, 1, 2)
                segments = np.concatenate([points[:-1], points[1:]], axis=1)

                fig2, ax2 = plt.subplots(figsize=(12, 8))
                norm = mpl.colors.Normalize(vmin=speed.min(), vmax=speed.max())
                lc = mpl.collections.LineCollection(
                    segments, cmap='RdYlGn', norm=norm, linewidth=4)
                lc.set_array(speed)
                ax2.add_collection(lc)
                ax2.autoscale()
                ax2.axis('equal')
                ax2.axis('off')
                plt.colorbar(lc, ax=ax2, label='Speed (km/h)')
                ax2.set_title(f'{driver1} Speed Map — {race} {year}',
                              fontsize=14, fontweight='bold')
                st.pyplot(fig2)

            except Exception as e:
                st.error(f"❌ Error loading telemetry: {e}")