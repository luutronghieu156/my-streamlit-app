import os
import pandas as pd
import plotly.express as px


def plot_top_categories():
    """Top 15 Thể Loại Phổ Biến"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_cat = df.dropna(subset=["category"])
    categories = df_cat["category"].str.split(", ").explode().value_counts().head(15)
    fig = px.bar(x=categories.values, y=categories.index, orientation="h",
                 title="📂 Top 15 Thể Loại Phổ Biến",
                 labels={"x": "Số Games", "y": "Thể Loại"},
                 color=categories.values, color_continuous_scale="Plasma")
    fig.update_layout(height=500)
    return fig


if __name__ == "__main__":
    fig = plot_top_categories()
    fig.write_image("Images/top_categories.png")
    fig.show()
