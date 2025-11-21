import os
import pandas as pd
import plotly.express as px


def plot_top10_games():
    """Top 10 Games Được Đánh Giá Cao Nhất"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    top_10_rated = df.nlargest(10, "rating")[["name", "rating", "usersrated"]].reset_index(drop=True)
    top_10_rated.index = top_10_rated.index + 1
    fig = px.bar(top_10_rated, y="name", x="rating", orientation="h",
                 title="🏆 Top 10 Games Được Đánh Giá Cao Nhất",
                 color="rating", color_continuous_scale="Viridis",
                 hover_data=["usersrated"])
    fig.update_layout(height=400, yaxis_title="Tên Game", xaxis_title="Rating")
    return fig


if __name__ == "__main__":
    fig = plot_top10_games()
    fig.write_image("Images/top10_games.png")
    fig.show()
