import os
import pandas as pd
import plotly.express as px


def plot_sunburst_categories():
    """Interactive Treemap: Category vs Complexity vs Rating"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_tree = df.dropna(subset=["category", "rating", "averageweight"])
    
    # Extract main category
    df_tree = df_tree.copy()
    df_tree["main_cat"] = df_tree["category"].apply(lambda x: x.split(",")[0].strip() if x else "Unknown")
    
    # Create complexity bins
    df_tree["complexity_bin"] = pd.cut(df_tree["averageweight"], 
                                        bins=[0, 2, 3, 4, 5], 
                                        labels=["Easy", "Medium", "Hard", "VeryHard"],
                                        include_lowest=True).astype(str)
    
    # Group data for treemap
    tree_data = df_tree.groupby(["main_cat", "complexity_bin"], observed=True).agg({
        "rating": "mean",
        "name": "count"
    }).reset_index()
    tree_data.columns = ["category", "complexity", "avg_rating", "game_count"]
    
    # Create interactive treemap
    fig = px.treemap(tree_data, 
                     path=["category", "complexity"],
                     values="game_count",
                     color="avg_rating",
                     color_continuous_scale="RdYlGn",
                     hover_data={"avg_rating": ":.2f", "game_count": True},
                     title="📊 Category x Complexity Matrix - Rating Distribution")
    
    fig.update_layout(height=600)
    return fig


if __name__ == "__main__":
    fig = plot_sunburst_categories()
    fig.write_image("Images/sunburst_categories.png")
    fig.show()


if __name__ == "__main__":
    fig = plot_sunburst_categories()
    fig.write_image("Images/sunburst_categories.png")
    fig.show()
