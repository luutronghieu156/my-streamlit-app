import os
import pandas as pd
import plotly.express as px


def plot_minmax_players():
    """So Sánh Min vs Max Người Chơi"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_players_stats = df.dropna(subset=["min_players", "max_players"])
    players_summary = pd.DataFrame({
        "Min Người Chơi": [df_players_stats["min_players"].mean()],
        "Max Người Chơi": [df_players_stats["max_players"].mean()],
        "Thêm Người": [df_players_stats["max_players"].mean() - df_players_stats["min_players"].mean()]
    })
    fig = px.bar(players_summary.T, x=players_summary.T.index, 
                 title="👥 So Sánh Min vs Max Người Chơi",
                 labels={"value": "Số Người", "index": "Loại"},
                 color=players_summary.T.index,
                 text_auto=".1f")
    fig.update_layout(height=400, showlegend=False)
    return fig


if __name__ == "__main__":
    fig = plot_minmax_players()
    fig.write_image("Images/minmax_players.png")
    fig.show()
