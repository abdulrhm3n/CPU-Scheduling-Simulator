
import pandas as pd
import plotly.express as px


def create_gantt_chart(gantt_segments, algorithm):

    # --------------------------------------
    # PREPARE CHART DATA
    # --------------------------------------

    chart_data = []

    for segment in gantt_segments:

        chart_data.append({
            "Process": segment["Process"],
            "Start": segment["Start"],
            "End": segment["End"],
            "Duration": segment["End"] - segment["Start"]
        })

    gantt_df = pd.DataFrame(chart_data)

    if gantt_df.empty:
        fig = px.bar(
            title="No execution data available"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#151A2D",
            plot_bgcolor="#202A40",
            font=dict(color="#F1F2FA")
        )

        return fig

    # --------------------------------------
    # PROCESS COLORS
    # --------------------------------------

    colors = [
        "#7663D8",
        "#39B9C9",
        "#E69A54",
        "#D76DAB",
        "#58B68A",
        "#5278D8",
        "#B78AE0",
        "#D9A441",
        "#4EABC1",
        "#C16D87"
    ]

    process_names = gantt_df["Process"].unique().tolist()

    color_map = {}

    color_index = 0

    for process in process_names:

        if process == "Idle":
            color_map[process] = "#515B73"

        else:
            color_map[process] = colors[
                color_index % len(colors)
            ]

            color_index += 1

    # --------------------------------------
    # CREATE GANTT CHART
    # --------------------------------------

    fig = px.bar(
        gantt_df,
        x="Duration",
        y="Process",
        orientation="h",
        base="Start",
        text="Process",
        color="Process",
        color_discrete_map=color_map,
        category_orders={
            "Process": process_names
        },
        hover_data={
            "Start": True,
            "End": True,
            "Duration": True,
            "Process": False
        }
    )

    # --------------------------------------
    # CHART SIZE
    # --------------------------------------

    process_count = len(process_names)

    chart_height = max(
        280,
        process_count * 65 + 100
    )

    # --------------------------------------
    # CHART DESIGN
    # --------------------------------------

    fig.update_layout(

        title=dict(
            text=f"{algorithm} Execution Timeline",
            font=dict(
                size=18,
                color="#F1F2FA"
            ),
            x=0.02,
            xanchor="left"
        ),

        template="plotly_dark",

        paper_bgcolor="#151A2D",
        plot_bgcolor="#202A40",

        font=dict(
            family="Arial",
            color="#F1F2FA",
            size=12
        ),

        height=chart_height,

        showlegend=False,

        bargap=0.45,

        xaxis=dict(
            title="Execution Time",
            showgrid=True,
            gridcolor="#303956",
            zeroline=False,
            color="#AEB7D0",
            title_font=dict(size=12),
            tickfont=dict(size=11)
        ),

        yaxis=dict(
            title="Process",
            autorange="reversed",
            showgrid=False,
            color="#AEB7D0",
            title_font=dict(size=12),
            tickfont=dict(size=12),
            categoryorder="array",
            categoryarray=process_names
        ),

        margin=dict(
            l=65,
            r=25,
            t=65,
            b=45
        ),

        hoverlabel=dict(
            bgcolor="#101426",
            bordercolor="#7663D8",
            font=dict(
                color="#FFFFFF",
                size=12
            )
        )
    )

    # --------------------------------------
    # BAR DESIGN
    # --------------------------------------

    fig.update_traces(

        width=0.48,

        textposition="inside",

        insidetextanchor="middle",

        textfont=dict(
            size=11,
            color="#FFFFFF"
        ),

        marker=dict(
            line=dict(
                width=1,
                color="rgba(255,255,255,0.12)"
            )
        ),

        hovertemplate=(
            "<b>%{y}</b><br>"
            "Start: %{base}<br>"
            "Duration: %{x}<br>"
            "<extra></extra>"
        )
    )

    return fig
