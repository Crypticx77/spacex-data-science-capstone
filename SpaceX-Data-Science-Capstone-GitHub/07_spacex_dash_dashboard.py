from __future__ import annotations

import sys
from pathlib import Path


# Use the workspace-local dependencies when they are available. On a normal
# Python installation, Dash and Plotly can instead be installed with pip.
APP_DIR = Path(__file__).resolve().parent
LOCAL_DEPS = APP_DIR.parent / "work" / "python_deps"
if LOCAL_DEPS.exists() and str(LOCAL_DEPS) not in sys.path:
    sys.path.insert(0, str(LOCAL_DEPS))

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html


DATA_PATH = APP_DIR / "spacex_launch_dash.csv"
spacex_df = pd.read_csv(DATA_PATH)

MIN_PAYLOAD = 0
MAX_PAYLOAD = 10000
SITE_OPTIONS = [
    {"label": "All Sites", "value": "ALL"},
    *[
        {"label": site, "value": site}
        for site in sorted(spacex_df["Launch Site"].unique())
    ],
]

TOTAL_LAUNCHES = len(spacex_df)
TOTAL_SUCCESSES = int(spacex_df["class"].sum())
OVERALL_SUCCESS_RATE = TOTAL_SUCCESSES / TOTAL_LAUNCHES


app = Dash(__name__)
app.title = "SpaceX Launch Records Dashboard"
server = app.server


CARD_STYLE = {
    "background": "#ffffff",
    "border": "1px solid #dbe3ef",
    "borderRadius": "14px",
    "boxShadow": "0 8px 24px rgba(18, 43, 70, 0.08)",
    "padding": "18px 20px",
}


app.layout = html.Div(
    style={
        "minHeight": "100vh",
        "background": "linear-gradient(180deg, #eef5fb 0%, #f8fafc 100%)",
        "fontFamily": "Arial, Helvetica, sans-serif",
        "color": "#17324d",
        "padding": "28px",
    },
    children=[
        html.Div(
            style={"maxWidth": "1240px", "margin": "0 auto"},
            children=[
                html.Div(
                    style={
                        "background": "linear-gradient(120deg, #071a2b, #123d63)",
                        "borderRadius": "18px",
                        "padding": "26px 30px",
                        "color": "white",
                        "marginBottom": "20px",
                        "boxShadow": "0 12px 30px rgba(7, 26, 43, 0.18)",
                    },
                    children=[
                        html.Div(
                            "SPACE EXPLORATION ANALYTICS",
                            style={
                                "fontSize": "12px",
                                "letterSpacing": "2.2px",
                                "color": "#65c7f7",
                                "fontWeight": "700",
                            },
                        ),
                        html.H1(
                            "SpaceX Launch Records Dashboard",
                            style={"margin": "7px 0 5px", "fontSize": "32px"},
                        ),
                        html.P(
                            "Explore landing success by launch site, payload mass, and booster version.",
                            style={"margin": 0, "color": "#d8e7f5"},
                        ),
                    ],
                ),
                html.Div(
                    style={
                        "display": "grid",
                        "gridTemplateColumns": "repeat(3, minmax(0, 1fr))",
                        "gap": "14px",
                        "marginBottom": "20px",
                    },
                    children=[
                        html.Div(
                            style=CARD_STYLE,
                            children=[
                                html.Div("TOTAL LAUNCHES", style={"fontSize": "12px", "color": "#64748b"}),
                                html.Div(f"{TOTAL_LAUNCHES}", style={"fontSize": "30px", "fontWeight": "700"}),
                            ],
                        ),
                        html.Div(
                            style=CARD_STYLE,
                            children=[
                                html.Div("SUCCESSFUL LANDINGS", style={"fontSize": "12px", "color": "#64748b"}),
                                html.Div(f"{TOTAL_SUCCESSES}", style={"fontSize": "30px", "fontWeight": "700", "color": "#11845b"}),
                            ],
                        ),
                        html.Div(
                            style=CARD_STYLE,
                            children=[
                                html.Div("OVERALL SUCCESS RATE", style={"fontSize": "12px", "color": "#64748b"}),
                                html.Div(f"{OVERALL_SUCCESS_RATE:.1%}", style={"fontSize": "30px", "fontWeight": "700", "color": "#1367a8"}),
                            ],
                        ),
                    ],
                ),
                html.Div(
                    style={**CARD_STYLE, "marginBottom": "20px"},
                    children=[
                        html.Label(
                            "Launch site",
                            htmlFor="site-dropdown",
                            style={"display": "block", "fontWeight": "700", "marginBottom": "8px"},
                        ),
                        dcc.Dropdown(
                            id="site-dropdown",
                            options=SITE_OPTIONS,
                            value="ALL",
                            placeholder="Select a Launch Site",
                            searchable=True,
                            clearable=False,
                        ),
                    ],
                ),
                html.Div(
                    style={
                        "display": "grid",
                        "gridTemplateColumns": "minmax(340px, 0.85fr) minmax(520px, 1.45fr)",
                        "gap": "20px",
                        "marginBottom": "20px",
                    },
                    children=[
                        html.Div(
                            style=CARD_STYLE,
                            children=[dcc.Graph(id="success-pie-chart", config={"displayModeBar": False})],
                        ),
                        html.Div(
                            style=CARD_STYLE,
                            children=[
                                html.Div(
                                    "Payload range (kg)",
                                    style={"fontWeight": "700", "margin": "2px 8px 14px"},
                                ),
                                dcc.RangeSlider(
                                    id="payload-slider",
                                    min=MIN_PAYLOAD,
                                    max=MAX_PAYLOAD,
                                    step=1000,
                                    marks={value: f"{value:,}" for value in range(0, 10001, 2000)},
                                    value=[MIN_PAYLOAD, MAX_PAYLOAD],
                                    tooltip={"placement": "bottom", "always_visible": False},
                                ),
                                dcc.Graph(
                                    id="success-payload-scatter-chart",
                                    config={"displayModeBar": False},
                                    style={"marginTop": "12px"},
                                ),
                            ],
                        ),
                    ],
                ),
                html.Div(
                    style={**CARD_STYLE, "fontSize": "14px", "lineHeight": "1.6"},
                    children=[
                        html.B("How to use this dashboard: "),
                        "Choose a launch site to compare successful and failed landings. "
                        "Adjust the payload slider to isolate payload ranges; scatter-point colors identify booster families.",
                    ],
                ),
            ],
        )
    ],
)


@app.callback(
    Output(component_id="success-pie-chart", component_property="figure"),
    Input(component_id="site-dropdown", component_property="value"),
)
def update_pie_chart(entered_site: str):
    if entered_site == "ALL":
        successful_by_site = (
            spacex_df.loc[spacex_df["class"] == 1, "Launch Site"]
            .value_counts()
            .rename_axis("Launch Site")
            .reset_index(name="Successful Launches")
        )
        figure = px.pie(
            successful_by_site,
            values="Successful Launches",
            names="Launch Site",
            hole=0.42,
            title="Total Successful Launches by Site",
            color_discrete_sequence=px.colors.qualitative.Safe,
        )
    else:
        site_df = spacex_df[spacex_df["Launch Site"] == entered_site]
        outcomes = (
            site_df["class"]
            .value_counts()
            .reindex([0, 1], fill_value=0)
            .rename_axis("class")
            .reset_index(name="Launches")
        )
        outcomes["Outcome"] = outcomes["class"].map({0: "Failed", 1: "Successful"})
        figure = px.pie(
            outcomes,
            values="Launches",
            names="Outcome",
            hole=0.42,
            title=f"Landing Outcomes at {entered_site}",
            color="Outcome",
            color_discrete_map={"Successful": "#18a674", "Failed": "#e85d5d"},
        )

    figure.update_traces(textposition="inside", textinfo="percent+label")
    figure.update_layout(
        template="plotly_white",
        margin={"l": 10, "r": 10, "t": 60, "b": 10},
        legend_title_text="",
        font={"color": "#17324d"},
    )
    return figure


@app.callback(
    Output(
        component_id="success-payload-scatter-chart",
        component_property="figure",
    ),
    [
        Input(component_id="site-dropdown", component_property="value"),
        Input(component_id="payload-slider", component_property="value"),
    ],
)
def update_scatter_plot(entered_site: str, payload_range: list[int]):
    low_payload, high_payload = payload_range
    filtered_df = spacex_df[
        spacex_df["Payload Mass (kg)"].between(low_payload, high_payload)
    ]

    if entered_site != "ALL":
        filtered_df = filtered_df[filtered_df["Launch Site"] == entered_site]
        title_site = entered_site
    else:
        title_site = "All Sites"

    figure = px.scatter(
        filtered_df,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        hover_data=["Launch Site", "Booster Version"],
        title=(
            f"Landing Outcome by Payload and Booster - {title_site} "
            f"({low_payload:,}-{high_payload:,} kg)"
        ),
        labels={"class": "Landing Outcome"},
        color_discrete_sequence=px.colors.qualitative.Bold,
    )
    figure.update_traces(marker={"size": 11, "opacity": 0.82, "line": {"width": 0.6, "color": "white"}})
    figure.update_yaxes(
        tickmode="array",
        tickvals=[0, 1],
        ticktext=["Failed", "Successful"],
        range=[-0.15, 1.15],
    )
    figure.update_layout(
        template="plotly_white",
        margin={"l": 20, "r": 10, "t": 62, "b": 20},
        legend_title_text="Booster",
        font={"color": "#17324d"},
    )
    return figure


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8050, debug=False)
