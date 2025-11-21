import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from wordcloud import WordCloud


def plot_histogram():
    df = pd.read_csv("Data/boardgames_CLEANED.csv")
    df_hist = df.dropna(subset=["rating"])
    fig_hist = px.histogram(df_hist, x="rating", nbins=30,
        title="Phân bố điểm đánh giá (Rating)",
        marginal="box",
        hover_data=df_hist.columns,
        color_discrete_sequence=["skyblue"])
    fig_hist.update_layout(bargap=0.05)
    return fig_hist

if __name__ == "__main__":
    fig_hist = plot_histogram()
    fig_hist.write_image("Images/histogram.png")
    fig_hist.show()