import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from wordcloud import WordCloud

# Read and prepare data
df = pd.read_csv("Data/boardgames_CLEANED.csv")

corr_cols = ["rating", "usersrated", "averageweight", "time_avg", "yearpublished"]
df_corr = df[corr_cols].dropna()
corr = df_corr.corr()
plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Heatmap tương quan giữa các biến số")
plt.tight_layout()
plt.savefig("Images/heatmap.png")
plt.show()

