import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from wordcloud import WordCloud


def plot_treemap():
    df = pd.read_csv("Data/boardgames_CLEANED.csv")
    df["main_category"] = df["category"].fillna("Unknown").astype(str).apply(
        lambda s: s.split(",")[0].strip() if s else "Unknown"
    )
    cat_stats = df.groupby("main_category", as_index=False).agg(
        count=("name","count"), avg_rating=("rating","mean"))
    fig_treemap = px.treemap(cat_stats, path=["main_category"], values="count",
        color="avg_rating", color_continuous_scale="RdYlGn",
        title="Treemap: Thể loại và Rating trung bình")
    return fig_treemap

if __name__ == "__main__":
    fig_treemap = plot_treemap()
    fig_treemap.write_image("Images/treemap.png")
    fig_treemap.show()