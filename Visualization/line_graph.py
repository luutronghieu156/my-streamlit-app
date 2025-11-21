import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from wordcloud import WordCloud


def plot_line_graph():
    df = pd.read_csv("Data/boardgames_CLEANED.csv")
    df_line = df.dropna(subset=["rating", "yearpublished"])
    rating_by_year = df_line.groupby("yearpublished", as_index=False)["rating"].mean()
    fig_line = px.line(rating_by_year, x="yearpublished", y="rating",
                      title="Xu hướng điểm đánh giá trung bình theo năm", markers=True)
    fig_line.update_traces(line=dict(color="orange"))
    return fig_line

if __name__ == "__main__":
    fig_line = plot_line_graph()
    fig_line.write_image("Images/line_graph.png")
    fig_line.show()