import os
import pandas as pd
import plotly.express as px


def plot_usersrated_vs_rating():
    """Mối Quan Hệ Lượt Đánh Giá và Rating"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_rating_users = df.dropna(subset=["usersrated", "rating"])
    fig = px.scatter(df_rating_users, x="usersrated", y="rating",
                     trendline="ols", size="averageweight",
                     hover_data=["name"],
                     title="💬 Lượt Đánh Giá vs Rating",
                     labels={"usersrated": "Số Lượt Đánh Giá", "rating": "Rating"},
                     color_discrete_sequence=["#FF6B6B"])
    fig.update_layout(height=500)
    return fig


if __name__ == "__main__":
    fig = plot_usersrated_vs_rating()
    fig.write_image("Images/usersrated_vs_rating.png")
    fig.show()
