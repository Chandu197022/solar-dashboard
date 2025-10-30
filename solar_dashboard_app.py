import pandas as pd
import sqlite3
import plotly.graph_objects as go
from dash import Dash, html, dcc
import dash_bootstrap_components as dbc

# ---------- Load CSV ----------
df = pd.read_csv("Plant_1_Generation_Data.csv")
df['DATE_TIME'] = pd.to_datetime(df['DATE_TIME'], dayfirst=True, errors='coerce')

# ---------- Save to SQLite ----------
conn = sqlite3.connect("solar_data.db")
df.to_sql("solar_generation", conn, if_exists="replace", index=False)
conn.close()

# ---------- Summary Metrics ----------
total_yield = df["TOTAL_YIELD"].max()
avg_dc_power = df["DC_POWER"].mean()
avg_ac_power = df["AC_POWER"].mean()
avg_efficiency = (df["AC_POWER"].sum() / df["DC_POWER"].sum()) * 100

# ---------- Plotly Charts ----------
# DC Power
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df["DATE_TIME"], y=df["DC_POWER"],
    mode='lines', name='DC Power',
    line=dict(color='#00FFFF', width=2),
    fill='tozeroy'
))
fig1.update_layout(
    title="🌞 DC Power Generation Over Time",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
)

# AC Power
fig2 = go.Figure()
fig2.add_trace(go.Scatter(
    x=df["DATE_TIME"], y=df["AC_POWER"],
    mode='lines', name='AC Power',
    line=dict(color='#FFB347', width=2)
))
fig2.update_layout(
    title="⚡ AC Power Output Over Time",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
)

# Efficiency
fig3 = go.Figure()
fig3.add_trace(go.Scatter(
    x=df["DATE_TIME"], y=df["AC_POWER"] / df["DC_POWER"],
    mode='lines', name='Efficiency Ratio',
    line=dict(color='#00FF7F', width=2)
))
fig3.update_layout(
    title="🔋 DC vs AC Power Efficiency",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
)

# Total Yield by Source
fig4 = go.Figure()
fig4.add_trace(go.Bar(
    x=df["SOURCE_KEY"].unique(),
    y=df.groupby("SOURCE_KEY")["TOTAL_YIELD"].max(),
    marker_color='rgb(255, 99, 71)'
))
fig4.update_layout(
    title="🏭 Total Yield by Source",
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
)

# ---------- Dash Web App ----------
app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])
server = app.server  # Required for Render

app.layout = html.Div([
    html.H1("☀️ Solar Data Logger Dashboard",
            style={'textAlign': 'center', 'marginTop': '30px', 'color': '#FFD700'}),

    html.P("Built using Python • SQLite • Plotly • Dash",
           style={'textAlign': 'center', 'color': 'lightgray'}),

    html.Div([
        dbc.Card([
            html.H4("Total Yield", style={'color': '#00FFFF'}),
            html.H2(f"{total_yield:.2f}")
        ], body=True, class_name="bg-dark text-light m-2 rounded-4 shadow"),

        dbc.Card([
            html.H4("Avg DC Power", style={'color': '#00FFFF'}),
            html.H2(f"{avg_dc_power:.2f}")
        ], body=True, class_name="bg-dark text-light m-2 rounded-4 shadow"),

        dbc.Card([
            html.H4("Avg AC Power", style={'color': '#00FFFF'}),
            html.H2(f"{avg_ac_power:.2f}")
        ], body=True, class_name="bg-dark text-light m-2 rounded-4 shadow"),

        dbc.Card([
            html.H4("Efficiency", style={'color': '#00FFFF'}),
            html.H2(f"{avg_efficiency:.2f}%")
        ], body=True, class_name="bg-dark text-light m-2 rounded-4 shadow"),
    ], style={'display': 'flex', 'justifyContent': 'center', 'flexWrap': 'wrap'}),

    html.Div([
        dcc.Graph(figure=fig1),
        dcc.Graph(figure=fig2),
        dcc.Graph(figure=fig3),
        dcc.Graph(figure=fig4),
    ], style={'width': '90%', 'margin': 'auto'}),

    html.Hr(style={'borderColor': 'rgba(255,255,255,0.2)'}),
    html.P("© 2025 Solar Data Logger Dashboard | Created by RONGALI CHANDRA KIRAN",
           style={'textAlign': 'center', 'color': 'gray', 'marginBottom': '20px'})
])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
