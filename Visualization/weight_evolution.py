import os
import pandas as pd
import plotly.express as px


def plot_weight_evolution():
    """Sự Tiến Hóa Độ Phức Tạp Qua Năm"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_weight_year = df.dropna(subset=["averageweight", "yearpublished"])
    top_years = df_weight_year['yearpublished'].value_counts().head(10).index
    df_weight_year_top = df_weight_year[df_weight_year['yearpublished'].isin(top_years)]
    fig = px.box(df_weight_year_top, x="yearpublished", y="averageweight",
                 title="📊 Sự Tiến Hóa Độ Phức Tạp Qua Năm",
                 labels={"yearpublished": "Năm", "averageweight": "Độ Phức Tạp"},
                 color_discrete_sequence=["#AA96DA"])
    fig.update_layout(height=500)
    return fig


if __name__ == "__main__":
    fig = plot_weight_evolution()
    fig.write_image("Images/weight_evolution.png")
    fig.show()
