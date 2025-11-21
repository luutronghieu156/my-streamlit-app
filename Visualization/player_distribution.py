import os
import pandas as pd
import plotly.express as px


def plot_player_distribution():
    """Phân Bố Số Người Chơi"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_players = df.dropna(subset=["min_players", "max_players"])
    df_players["player_range"] = df_players.apply(lambda x: f"{int(x['min_players'])}-{int(x['max_players'])}", axis=1)
    player_dist = df_players["player_range"].value_counts().head(15).sort_values(ascending=True)
    fig = px.bar(y=player_dist.index, x=player_dist.values, 
                  title="👥 Phân Bố Games Theo Số Người Chơi",
                  labels={"x": "Số Games", "y": "Khoảng Người Chơi"},
                  color=player_dist.values, color_continuous_scale="Blues",
                  orientation="h")
    fig.update_layout(height=400)
    return fig


if __name__ == "__main__":
    fig = plot_player_distribution()
    fig.write_image("Images/player_distribution.png")
    fig.show()
