"""Delhi AQI historical replay dashboard and manual research prototype."""

import json
from pathlib import Path

import joblib
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st


ROOT = Path(__file__).parent
st.set_page_config(
    page_title="Delhi AQI Replay",
    page_icon="◌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PALETTE = {
    "paper": "#f4eee4",
    "surface": "#fffaf2",
    "ink": "#382b2b",
    "muted": "#786a65",
    "line": "#e5d8cc",
    "burgundy": "#782b40",
    "burgundy_light": "#a45a68",
    "clay": "#bd805f",
    "history": "#93857b",
}


st.markdown(
    f"""
    <style>
    :root {{ color-scheme: light; }}
    [data-testid="stAppViewContainer"] {{
        background:
          radial-gradient(ellipse at 92% 0%, rgba(255,250,241,.96) 0, rgba(255,250,241,0) 34%),
          linear-gradient(145deg, #f8f2e9 0%, #f2e9dd 54%, #eee2d6 100%);
        color: {PALETTE['ink']};
    }}
    [data-testid="stHeader"] {{ background: rgba(248,242,233,.68); }}
    [data-testid="stMainBlockContainer"] {{ max-width: 1440px; padding-top: 1.1rem; }}
    h1, h2, h3 {{ color: {PALETTE['ink']}; letter-spacing: -.025em; }}
    h1 {{ font-family: Georgia, 'Times New Roman', serif; font-size: clamp(2rem, 4vw, 3.15rem) !important; line-height: 1.04 !important; }}
    h2 {{ font-size: 1.2rem !important; }}
    p, label, [data-testid="stCaptionContainer"] {{ color: {PALETTE['muted']}; }}
    [data-testid="stTabs"] [role="tablist"] {{ gap: .45rem; border-bottom: 1px solid {PALETTE['line']}; }}
    [data-testid="stTabs"] button[role="tab"] {{ border-radius: 999px 999px 0 0; color: {PALETTE['muted']}; }}
    [data-testid="stTabs"] button[aria-selected="true"] {{ color: {PALETTE['burgundy']}; border-bottom-color: {PALETTE['burgundy']}; }}
    [data-testid="stMetric"] {{
        min-height: 112px; padding: 16px 18px; border: 1px solid rgba(229,216,204,.92);
        border-radius: 15px; background: linear-gradient(145deg, rgba(255,250,242,.88), rgba(255,255,255,.56));
        box-shadow: 0 8px 24px rgba(91,57,32,.055); backdrop-filter: blur(12px);
    }}
    [data-testid="stMetricLabel"] {{ color: {PALETTE['muted']}; font-size: .78rem; }}
    [data-testid="stMetricValue"] {{ color: {PALETTE['burgundy']}; font-family: Georgia, 'Times New Roman', serif; }}
    [data-testid="stAlert"] {{ border-radius: 13px; border: 1px solid #e8d8c7; background: rgba(255,250,242,.72); }}
    [data-testid="stPlotlyChart"], [data-testid="stImage"] {{ border-radius: 16px; }}
    div[data-baseweb="select"] > div, [data-testid="stDateInput"] input, [data-testid="stNumberInput"] input {{
        border-radius: 10px; border-color: {PALETTE['line']}; background: rgba(255,250,242,.76);
    }}
    .hero {{
        display:flex; justify-content:space-between; align-items:center; gap:22px; margin:0 0 20px;
        padding:24px 28px; border:1px solid rgba(229,216,204,.9); border-radius:20px;
        background:linear-gradient(115deg, rgba(255,250,242,.95), rgba(249,239,226,.75));
        box-shadow:0 12px 32px rgba(91,57,32,.07); backdrop-filter:blur(16px);
    }}
    .eyebrow {{ color:{PALETTE['burgundy']}; font:700 10px/1.3 Inter,system-ui,sans-serif; letter-spacing:.15em; text-transform:uppercase; margin-bottom:9px; }}
    .hero-copy {{ max-width:790px; }}
    .hero-title {{ color:{PALETTE['ink']}; font:600 clamp(30px,4.1vw,52px)/1.02 Georgia,'Times New Roman',serif; letter-spacing:-.035em; }}
    .hero-sub {{ margin-top:10px; color:{PALETTE['muted']}; font-size:14px; line-height:1.55; }}
    .live-pill {{ flex:0 0 auto; padding:9px 13px; border:1px solid #e9d6d1; border-radius:999px; color:{PALETTE['burgundy']}; background:rgba(246,232,226,.76); font-size:12px; font-weight:650; white-space:nowrap; }}
    .story {{ display:grid; grid-template-columns:minmax(0,1fr) 36px minmax(0,1.2fr) 36px minmax(0,1fr); align-items:center; gap:8px; margin:2px 0 18px; }}
    .story-card {{ min-height:94px; padding:14px 17px; border:1px solid #e5d8cc; border-radius:15px; background:linear-gradient(145deg,rgba(255,250,242,.92),rgba(255,255,255,.54)); box-shadow:0 7px 21px rgba(91,57,32,.045); }}
    .story-card.focus {{ border-color:#8b4354; background:linear-gradient(128deg,#70263d,#914153); color:#fff8ef; box-shadow:0 10px 23px rgba(112,38,61,.19); }}
    .story-label {{ color:{PALETTE['muted']}; font-size:10px; font-weight:700; letter-spacing:.1em; }}
    .story-card.focus .story-label {{ color:#f0d9d2; }}
    .story-value {{ display:block; margin-top:6px; color:{PALETTE['ink']}; font:600 24px/1.1 Georgia,'Times New Roman',serif; font-variant-numeric:tabular-nums; }}
    .story-card.focus .story-value {{ color:#fff9ef; font:650 24px/1.1 Inter,system-ui,sans-serif; }}
    .story-caption {{ display:block; margin-top:4px; color:{PALETTE['muted']}; font-size:11px; }}
    .story-card.focus .story-caption {{ color:#f2ded7; }}
    .story-arrow {{ color:{PALETTE['clay']}; text-align:center; font-size:23px; }}
    .section-head {{ display:flex; justify-content:space-between; align-items:flex-start; gap:12px; margin:3px 0 9px; }}
    .section-kicker {{ color:{PALETTE['burgundy']}; font-size:10px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; }}
    .glass-note {{ padding:13px 15px; border:1px solid rgba(229,216,204,.88); border-radius:13px; background:rgba(255,250,242,.62); color:{PALETTE['muted']}; font-size:12px; line-height:1.5; backdrop-filter:blur(10px); }}
    .footer-note {{ margin-top:16px; padding:11px 14px; border-left:3px solid {PALETTE['clay']}; border-radius:0 10px 10px 0; background:rgba(255,250,242,.62); color:{PALETTE['muted']}; font-size:11px; }}
    @media(max-width:760px) {{
        .hero {{ align-items:flex-start; flex-direction:column; padding:20px; }}
        .story {{ grid-template-columns:1fr; gap:7px; }} .story-arrow {{ transform:rotate(90deg); line-height:13px; }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_models():
    models = joblib.load(ROOT / "models" / "frozen_models.joblib")
    with (ROOT / "models" / "frozen_models.json").open(encoding="utf-8") as file:
        metadata = json.load(file)
    return models, metadata


@st.cache_data
def load_data():
    daily = pd.read_csv(ROOT / "app_data" / "daily_winter.csv", index_col=0, parse_dates=True)
    hourly = pd.read_csv(ROOT / "app_data" / "hourly_small.csv", index_col=0, parse_dates=True)
    daily.index = pd.DatetimeIndex(daily.index)
    hourly.index = pd.DatetimeIndex(hourly.index)
    return daily.sort_index(), hourly.sort_index()


models, meta = load_models()
features = meta["features"]
daily, hourly = load_data()


def category(aqi):
    if pd.isna(aqi):
        return "No reading"
    for upper, label in ((50, "Good"), (100, "Satisfactory"), (200, "Moderate"),
                         (300, "Poor"), (400, "Very Poor")):
        if aqi <= upper:
            return label
    return "Severe"


def fmt(value, digits=0, suffix=""):
    if pd.isna(value):
        return "—"
    return f"{value:.{digits}f}{suffix}"


def observed_any_crossing(origin, frame):
    """Return True/False only when the 48-hour observation can be classified."""
    future = frame.loc[origin + pd.Timedelta(hours=1): origin + pd.Timedelta(hours=48), "AQI"]
    if future.ge(301).fillna(False).any():
        return True, int(future.notna().sum()), len(future)
    if len(future) == 48 and future.notna().all():
        return False, 48, 48
    return None, int(future.notna().sum()), len(future)


def make_aqi_figure(origin, frame):
    start = origin - pd.Timedelta(hours=24)
    end = origin + pd.Timedelta(hours=48)
    window = frame.loc[start:end, "AQI"]
    before = window.loc[window.index <= origin]
    after = window.loc[window.index >= origin]
    fig, ax = plt.subplots(figsize=(11, 4.2), facecolor=PALETTE["surface"])
    ax.set_facecolor("#fffaf4")
    ax.axvspan(origin, end, color="#eadbd0", alpha=.42, zorder=0)
    ax.plot(before.index, before.values, color=PALETTE["history"], linewidth=2.25,
            solid_capstyle="round", label="Observed before issue", zorder=3)
    ax.plot(after.index, after.values, color=PALETTE["burgundy"], linewidth=2.8,
            solid_capstyle="round", label="Observed after issue", zorder=4)
    ax.axhline(301, color=PALETTE["clay"], linewidth=1.5, linestyle=(0, (4, 3)),
               label="301 threshold", zorder=2)
    ax.axvline(origin, color=PALETTE["burgundy_light"], linewidth=1.3,
               linestyle=(0, (3, 3)), zorder=2)
    if origin in frame.index and pd.notna(frame.at[origin, "AQI"]):
        ax.scatter([origin], [frame.at[origin, "AQI"]], s=54, color=PALETTE["burgundy"],
                   edgecolor=PALETTE["surface"], linewidth=1.7, zorder=5)
    future = frame.loc[origin + pd.Timedelta(hours=1): end, "AQI"].dropna()
    crossing = future[future >= 301]
    if not crossing.empty:
        cross_time = crossing.index[0]
        ax.scatter([cross_time], [crossing.iloc[0]], s=72, color=PALETTE["clay"],
                   edgecolor=PALETTE["surface"], linewidth=1.7, zorder=6)
        ax.annotate("First observed crossing", (cross_time, crossing.iloc[0]),
                    xytext=(8, 12), textcoords="offset points", color=PALETTE["burgundy"],
                    fontsize=8.5, fontweight="bold")
    ax.text(origin, .97, " 4 PM issue", transform=ax.get_xaxis_transform(),
            va="top", ha="left", color=PALETTE["burgundy"], fontsize=9, fontweight="bold")
    ax.set_xlim(start, end)
    ax.set_ylabel("City AQI", color=PALETTE["muted"], labelpad=9)
    ax.set_ylim(bottom=0)
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=12))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d\n%I %p"))
    ax.grid(axis="y", color="#e8ddd3", linewidth=.8)
    ax.tick_params(axis="both", colors=PALETTE["muted"], labelsize=8, length=0, pad=8)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(PALETTE["line"])
    ax.legend(loc="upper left", ncol=3, frameon=False, fontsize=8.5,
              labelcolor=PALETTE["muted"], bbox_to_anchor=(0, 1.14))
    fig.tight_layout(pad=1.2)
    return fig


def live_outlook(aqi, date, temp, humidity, wind):
    date = pd.Timestamp(date)
    winter_start = date.year if date.month >= 11 else date.year - 1
    row = pd.DataFrame([{
        "AQI": aqi,
        "season_day": (date - pd.Timestamp(winter_start, 11, 1)).days,
        "AT (°C)": temp,
        "RH (%)": humidity,
        "WS (m/s)": wind,
    }])[features]
    if aqi < 301:
        return {
            "mode": "onset",
            "exact": float(models["target_48h_301"].predict_proba(row)[0, 1]),
            "any": float(models["target_any_48h_301"].predict_proba(row)[0, 1]),
        }
    return {"mode": "clearance", "clear": float(models["clear_48h"].predict_proba(row)[0, 1])}


if daily.empty or hourly.empty:
    st.error("The dashboard data files are empty. Rebuild the app data before using the replay.")
    st.stop()

st.markdown(
    """
    <div class="hero">
      <div class="hero-copy">
        <div class="eyebrow">Delhi · Historical forecast explorer</div>
        <div class="hero-title">One forecast moment.<br>What happened next?</div>
        <div class="hero-sub">Replay a winter day from the 4 PM forecast origin through the next 48 hours. See the model's saved estimate beside the AQI that was later observed.</div>
      </div>
      <div class="live-pill">◷ &nbsp; Historical replay</div>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_replay, tab_try, tab_about = st.tabs(["Replay a winter day", "Try sample inputs", "How to read this"])


with tab_replay:
    date_col, season_col, info_col = st.columns([1.2, .9, 1.4], vertical_alignment="bottom")
    min_date, max_date = daily.index.min().date(), daily.index.max().date()
    available_days = daily.index.normalize().unique()
    default_day = available_days[min(60, len(available_days) - 1)].date()
    with date_col:
        selected_day = st.date_input("Choose a forecast origin", value=default_day,
                                     min_value=min_date, max_value=max_date,
                                     help="The dashboard uses the 4 PM city AQI row for the selected date.")
    origin = pd.Timestamp(selected_day) + pd.Timedelta(hours=16)
    with season_col:
        if origin in daily.index:
            season_text = f"Winter {int(daily.at[origin, 'season'])}–{int(daily.at[origin, 'season']) + 1}"
        else:
            season_text = "Winter day"
        st.markdown(f'<div class="glass-note"><b>{season_text}</b><br>Forecast issued at 4 PM · 48-hour window</div>',
                    unsafe_allow_html=True)
    with info_col:
        st.markdown('<div class="glass-note">Each saved score uses only earlier winters to train. The earliest winter has no prior training data, so its score is unavailable.</div>',
                    unsafe_allow_html=True)

    if origin not in daily.index or pd.isna(daily.at[origin, "AQI"]):
        st.info("There is no usable 4 PM city AQI row for this date. Choose another winter day from the dataset.")
    else:
        row = daily.loc[origin]
        aqi = row["AQI"]
        is_onset = aqi < 301
        predicted_probability = row["risk_any"] if is_onset else row["chance_clear"]
        predicted_label = "Chance of reaching 301+ at any hour" if is_onset else "Chance of falling below 301 by +48 h"
        actual_any, available_hours, _ = observed_any_crossing(origin, hourly)
        future48 = hourly.loc[origin + pd.Timedelta(hours=1):origin + pd.Timedelta(hours=48)]
        exact_aqi = row["AQI_at_plus_48h"]
        if is_onset:
            if actual_any is True:
                actual_label, actual_caption = "Reached 301+", f"{available_hours}/48 hourly values available"
            elif actual_any is False:
                actual_label, actual_caption = "Stayed below 301", "All 48 future hours are recorded"
            else:
                actual_label, actual_caption = "Not fully observed", f"Only {available_hours}/48 future hours are available"
        else:
            if pd.notna(exact_aqi):
                actual_label = "Below 301 at +48 h" if exact_aqi < 301 else "Still 301+ at +48 h"
                actual_caption = f"AQI at +48 h: {exact_aqi:.0f}"
            else:
                actual_label, actual_caption = "Outcome unavailable", "No reading at the exact +48 h point"

        prob_text = "Not available" if pd.isna(predicted_probability) else f"{predicted_probability:.0%}"
        st.markdown(
            f"""
            <div class="story" aria-label="At issue AQI {aqi:.0f}; model estimate {prob_text}; observed result {actual_label}">
              <div class="story-card"><span class="story-label">AT ISSUE · 4 PM</span><strong class="story-value">AQI {aqi:.0f}</strong><span class="story-caption">{category(aqi)} · {row['AT (°C)']:.1f} °C · humidity {row['RH (%)']:.0f}%</span></div>
              <div class="story-arrow" aria-hidden="true">→</div>
              <div class="story-card focus"><span class="story-label">MODEL ESTIMATE · NEXT 48 H</span><strong class="story-value">{prob_text}</strong><span class="story-caption">{predicted_label}</span></div>
              <div class="story-arrow" aria-hidden="true">→</div>
              <div class="story-card"><span class="story-label">WHAT FOLLOWED</span><strong class="story-value">{actual_label}</strong><span class="story-caption">{actual_caption}</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        plot_col, summary_col = st.columns([1.75, .8], gap="large")
        with plot_col:
            st.markdown('<div class="section-head"><div><div class="section-kicker">Before and after</div><h2>Observed AQI around this forecast</h2></div></div>',
                        unsafe_allow_html=True)
            st.caption("The burgundy line is the actual AQI after 4 PM. The shaded area is the 48-hour forecast window; the dotted line marks the 301 threshold.")
            st.pyplot(make_aqi_figure(origin, hourly), use_container_width=True)
        with summary_col:
            st.markdown('<div class="section-kicker">Forecast snapshot</div><h2>What was known at issue time</h2>',
                        unsafe_allow_html=True)
            st.metric("City AQI", fmt(aqi), category(aqi), delta_color="off")
            st.metric("Temperature", fmt(row["AT (°C)"], 1, " °C"))
            st.metric("Relative humidity", fmt(row["RH (%)"], 0, "%"))
            st.metric("Wind speed", fmt(row["WS (m/s)"], 1, " m/s"))

        detail_col, context_col = st.columns([1.15, .85], gap="large")
        with detail_col:
            st.markdown('<div class="section-kicker">Outcome check</div><h2>Observed during the 48-hour window</h2>',
                        unsafe_allow_html=True)
            if is_onset:
                exact_prob = row["risk_exact"]
                a, b = st.columns(2)
                a.metric("AQI at exactly +48 h", fmt(exact_aqi), category(exact_aqi), delta_color="off")
                b.metric("Any-hour crossing", "Yes" if actual_any is True else "No" if actual_any is False else "Unknown",
                         f"{available_hours} of 48 hours available", delta_color="off")
                st.caption("A 'No' is shown only when all 48 future hourly AQI values are present and none reaches 301.")
                if pd.notna(exact_prob):
                    st.caption(f"Separate exact +48 h probability: {exact_prob:.0%}. The main result above is the any-hour probability.")
            else:
                highest = future48["AQI"].max() if not future48.empty else np.nan
                a, b = st.columns(2)
                a.metric("AQI at exactly +48 h", fmt(exact_aqi), category(exact_aqi), delta_color="off")
                b.metric("Highest AQI in next 48 h", fmt(highest), category(highest), delta_color="off")
                st.caption("Because the AQI was already at or above 301 at issue time, this row shows the model's clearance probability.")
        with context_col:
            st.markdown('<div class="section-kicker">How to read it</div><h2>Past inputs, later outcome</h2>',
                        unsafe_allow_html=True)
            st.markdown('<div class="glass-note"><b>Before 4 PM</b><br>City AQI and weather are the information available at the forecast origin.</div>', unsafe_allow_html=True)
            st.markdown('<div style="height:8px"></div><div class="glass-note"><b>At 4 PM</b><br>The frozen model gives a probability for the selected outcome.</div>', unsafe_allow_html=True)
            st.markdown('<div style="height:8px"></div><div class="glass-note"><b>After 4 PM</b><br>Hourly CPCB AQI is used to check what actually happened.</div>', unsafe_allow_html=True)

        st.markdown('<div class="footer-note">Historical expanding-window replay only: each winter is scored using earlier winters. The model estimates probabilities, not a future AQI number. This page does not fetch live data and is not an official warning.</div>',
                    unsafe_allow_html=True)


with tab_try:
    st.markdown('<div class="section-kicker">Manual scenario</div><h2>Try a set of 4 PM inputs</h2>',
                unsafe_allow_html=True)
    st.caption("This is a what-if calculator, not a live forecast. Entered values are sent only to the frozen research model and are not saved.")
    left, right = st.columns(2, gap="large")
    with left:
        date_in = st.date_input("Forecast date", value=pd.Timestamp.today().date(), key="try_date")
        aqi_in = st.number_input("City AQI at 4 PM", min_value=0, max_value=500, value=240)
    with right:
        temp_in = st.number_input("Temperature (°C)", min_value=-5.0, max_value=45.0, value=18.0, step=.5)
        humidity_in = st.number_input("Relative humidity (%)", min_value=0.0, max_value=100.0, value=55.0, step=1.0)
        wind_in = st.number_input("Wind speed (m/s)", min_value=0.0, max_value=10.0, value=1.0, step=.1)
    if pd.Timestamp(date_in).month not in (11, 12, 1, 2):
        st.warning("The model was developed for November–February winter days. A result for this date is outside that scope.")
    if aqi_in < 301:
        first, second = st.columns(2)
        first.metric("Chance of reaching 301+ at any hour in 48 h", f"{live_outlook(aqi_in, date_in, temp_in, humidity_in, wind_in)['any']:.0%}")
        second.metric("Chance of AQI 301+ exactly at +48 h", f"{live_outlook(aqi_in, date_in, temp_in, humidity_in, wind_in)['exact']:.0%}")
    else:
        result = live_outlook(aqi_in, date_in, temp_in, humidity_in, wind_in)
        st.metric("Chance of falling below 301 by +48 h", f"{result['clear']:.0%}")
    st.markdown('<div class="footer-note">Inputs are not checked against CPCB observations, and the result should not be used for health or policy decisions.</div>',
                unsafe_allow_html=True)


with tab_about:
    st.markdown('<div class="section-kicker">Project notes</div><h2>What this dashboard shows</h2>',
                unsafe_allow_html=True)
    st.markdown(f"""
    This is a research prototype for **Delhi winter AQI threshold outcomes**. Historical replay scores are generated with an expanding window: each winter is scored by a model trained only on earlier winters. The first winter has no earlier training data, so its score is unavailable. The main historical view focuses on a 4 PM origin and an **any-hour 301+ crossing during the next 48 hours** when AQI starts below 301. When it starts at 301 or above, it shows the saved probability of falling below 301 by +48 hours.

    The model inputs are city AQI, winter day, temperature, relative humidity and wind speed. It does not forecast a numeric AQI value. Historical probability fields are shown only where the saved table contains a value.

    **Published research:** [Beyond Persistence: Understanding and Forecasting High-AQI Transitions in Delhi](https://doi.org/10.5281/zenodo.24722796) — Zenodo preprint, 1 December 2026. DOI: 10.5281/zenodo.24722796.

    The manual scenario tab applies the frozen model dated **{meta['frozen_on']}** to user-entered values. **Limits:** this page does not connect to the CPCB website or retrieve live readings. The probabilities are experimental research outputs, not official forecasts, health advice, or policy recommendations. See the project paper and README for study design and evaluation details.
    """)
