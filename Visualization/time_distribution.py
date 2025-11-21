import os
import pandas as pd
import plotly.express as px


def plot_time_distribution():
    """Phân Bố Thời Gian Chơi"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_time = df.dropna(subset=["time_avg"])
    fig = px.histogram(df_time, x="time_avg", nbins=25, 
                       title="⏱️ Phân Bố Thời Gian Chơi Trung Bình",
                       labels={"time_avg": "Thời Gian (phút)"},
                       color_discrete_sequence=["#4ECDC4"],
                       marginal="box")
    fig.update_layout(height=500, bargap=0.05)
    return fig


if __name__ == "__main__":
    fig = plot_time_distribution()
    fig.write_image("Images/time_distribution.png")
    fig.show()
