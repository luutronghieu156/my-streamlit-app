import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from wordcloud import WordCloud


def plot_scatter():
    df = pd.read_csv("Data/boardgames_CLEANED.csv")
    df_scatter = df.dropna(subset=["averageweight", "rating"])
    fig_scatter = px.scatter(df_scatter, x="averageweight", y="rating",
        color="yearpublished", hover_data=["name"],
        trendline="ols",
        title="Độ phức tạp (averageweight) vs Rating")
    return fig_scatter

if __name__ == "__main__":
    fig_scatter = plot_scatter()
    fig_scatter.write_image("Images/scatter.png")
    fig_scatter.show()