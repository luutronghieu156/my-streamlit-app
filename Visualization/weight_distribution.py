import os
import pandas as pd
import plotly.express as px


def plot_weight_distribution():
    """Phân Bố Độ Phức Tạp"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_weight = df.dropna(subset=["averageweight"])
    fig = px.histogram(df_weight, x="averageweight", nbins=20,
                       title="🎯 Phân Bố Độ Phức Tạp Trò Chơi",
                       labels={"averageweight": "Độ Phức Tạp"},
                       color_discrete_sequence=["#95E1D3"],
                       marginal="violin")
    fig.update_layout(height=500, bargap=0.05)
    return fig


if __name__ == "__main__":
    fig = plot_weight_distribution()
    fig.write_image("Images/weight_distribution.png")
    fig.show()
