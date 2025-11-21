import os
import pandas as pd
import plotly.express as px


def plot_time_vs_rating():
    """Mối Quan Hệ Thời Gian Chơi và Rating"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_time_rating = df.dropna(subset=["time_avg", "rating"])
    fig = px.scatter(df_time_rating, x="time_avg", y="rating",
                     trendline="ols",
                     hover_data=["name", "averageweight"],
                     title="⏰ Thời Gian Chơi vs Rating",
                     labels={"time_avg": "Thời Gian (phút)", "rating": "Rating"},
                     size="usersrated",
                     color_discrete_sequence=["#F38181"])
    fig.update_layout(height=500)
    return fig


if __name__ == "__main__":
    fig = plot_time_vs_rating()
    fig.write_image("Images/time_vs_rating.png")
    fig.show()
