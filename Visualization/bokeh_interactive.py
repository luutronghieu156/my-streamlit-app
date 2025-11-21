import os
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px


def plot_bokeh_interactive():
    """Interactive 3D Scatter: Rating vs Weight vs Users Rated"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(data_path)
    df_plot = df.dropna(subset=["rating", "averageweight", "usersrated", "name"])
    
    # Extract main category
    df_plot = df_plot.copy()
    df_plot["main_cat"] = df_plot["category"].apply(lambda x: x.split(",")[0].strip() if x else "Unknown")
    
    print(f"[DEBUG] Plot data: {len(df_plot)} games")
    
    # Create 3D scatter plot
    fig = go.Figure(data=[go.Scatter3d(
        x=df_plot['averageweight'],
        y=df_plot['rating'],
        z=df_plot['usersrated'],
        mode='markers',
        marker=dict(
            size=5,
            color=df_plot['rating'],  # Color by rating
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Rating"),
            line=dict(width=0.5, color='white')
        ),
        text=[f"<b>{name}</b><br>Rating: {rating:.2f}<br>Weight: {weight:.2f}<br>Users: {users:,.0f}<br>Category: {cat}" 
              for name, rating, weight, users, cat in zip(df_plot['name'], df_plot['rating'], 
                                                           df_plot['averageweight'], df_plot['usersrated'], 
                                                           df_plot['main_cat'])],
        hovertemplate='%{text}<extra></extra>'
    )])
    
    fig.update_layout(
        title='Interactive 3D: Rating vs Complexity vs Popularity',
        scene=dict(
            xaxis_title='Complexity (Average Weight)',
            yaxis_title='Rating',
            zaxis_title='Users Rated (thousands)'
        ),
        width=900,
        height=600,
        showlegend=False
    )
    
    print(f"[DEBUG] 3D plot created successfully")
    return fig


if __name__ == "__main__":
    fig = plot_bokeh_interactive()
    fig.show()

