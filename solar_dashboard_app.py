import pandas as pd
import sqlite3
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Load CSV
df = pd.read_csv("Plant_1_Generation_Data.csv")
df['DATE_TIME'] = pd.to_datetime(df['DATE_TIME'], dayfirst=True, errors='coerce')

# Save to SQLite
conn = sqlite3.connect("solar_data.db")
df.to_sql("solar_generation", conn, if_exists="replace", index=False)
conn.close()

# ---------- Dashboard Setup ----------
html_file = "solar_dashboard.html"

# Summary metrics
total_yield = df["TOTAL_YIELD"].max()
avg_dc_power = df["DC_POWER"].mean()
avg_ac_power = df["AC_POWER"].mean()
avg_efficiency = (df["AC_POWER"].sum() / df["DC_POWER"].sum()) * 100

# ---------- Plots ----------
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df["DATE_TIME"], y=df["DC_POWER"],
    mode='lines', name='DC Power',
    line=dict(color='#00FFFF', width=2),
    fill='tozeroy',
))
fig1.update_layout(
    title="🌞 DC Power Generation Over Time",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family="Poppins", size=14, color="white"),
)

fig2 = go.Figure()
fig2.add_trace(go.Scatter(
    x=df["DATE_TIME"], y=df["AC_POWER"],
    mode='lines', name='AC Power',
    line=dict(color='#FFB347', width=2),
))
fig2.update_layout(
    title="⚡ AC Power Output Over Time",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family="Poppins", size=14, color="white"),
)

fig3 = go.Figure()
fig3.add_trace(go.Scatter(
    x=df["DATE_TIME"], y=df["AC_POWER"]/df["DC_POWER"],
    mode='lines', name='Efficiency Ratio',
    line=dict(color='#00FF7F', width=2),
))
fig3.update_layout(
    title="🔋 DC vs AC Power Efficiency",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family="Poppins", size=14, color="white"),
)

fig4 = go.Figure()
fig4.add_trace(go.Bar(
    x=df["SOURCE_KEY"].unique(),
    y=df.groupby("SOURCE_KEY")["TOTAL_YIELD"].max(),
    marker_color='rgb(255, 99, 71)',
))
fig4.update_layout(
    title="🏭 Total Yield by Source",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family="Poppins", size=14, color="white"),
)

# ---------- Combine in HTML ----------
with open(html_file, "w", encoding="utf-8") as f:
    f.write(f"""
    <html>
    <head>
        <title>Solar Data Logger Dashboard</title>
        <script src="https://cdn.plot.ly/plotly-2.24.1.min.js"></script>
        <style>
            body {{
                background: radial-gradient(circle at top, #0a0f1f, #000);
                color: white;
                font-family: 'Poppins', sans-serif;
                text-align: center;
                margin: 0;
                padding: 0;
            }}
            .header {{
                padding: 30px;
                background: linear-gradient(90deg, #ff6600, #ffcc00);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                font-size: 2.5em;
                font-weight: bold;
            }}
            .cards {{
                display: flex;
                justify-content: center;
                gap: 20px;
                flex-wrap: wrap;
                margin-bottom: 20px;
            }}
            .card {{
                background: rgba(255,255,255,0.05);
                border: 1px solid rgba(255,255,255,0.1);
                border-radius: 15px;
                width: 220px;
                padding: 15px;
                box-shadow: 0 0 15px rgba(255,255,255,0.1);
            }}
            .card h3 {{
                color: #00FFFF;
                font-size: 1.2em;
                margin-bottom: 10px;
            }}
            .chart {{
                width: 90%;
                margin: 40px auto;
                background: rgba(255,255,255,0.02);
                border-radius: 20px;
                padding: 15px;
                box-shadow: 0 0 20px rgba(255,255,255,0.05);
            }}
            hr {{
                border: 0;
                height: 1px;
                background: rgba(255,255,255,0.2);
                margin: 40px 0;
            }}
        </style>
    </head>
    <body>
        <div class="header">☀️ Solar Data Logger Dashboard</div>
        <p>Built using Python • SQL • Plotly</p>
        
        <div class="cards">
            <div class="card"><h3>Total Yield</h3><p>{total_yield:.2f}</p></div>
            <div class="card"><h3>Avg DC Power</h3><p>{avg_dc_power:.2f}</p></div>
            <div class="card"><h3>Avg AC Power</h3><p>{avg_ac_power:.2f}</p></div>
            <div class="card"><h3>Efficiency</h3><p>{avg_efficiency:.2f}%</p></div>
        </div>

        <div class="chart">{fig1.to_html(include_plotlyjs=False, full_html=False)}</div>
        <div class="chart">{fig2.to_html(include_plotlyjs=False, full_html=False)}</div>
        <div class="chart">{fig3.to_html(include_plotlyjs=False, full_html=False)}</div>
        <div class="chart">{fig4.to_html(include_plotlyjs=False, full_html=False)}</div>

        <hr>
        <p>© 2025 Solar Data Logger Dashboard | Created by RONGALI CHANDRA KIRAN</p>
    </body>
    </html>
    """)

print("🌟 Modern dashboard generated successfully! Open 'solar_dashboard.html' to view.")