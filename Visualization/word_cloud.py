import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from wordcloud import WordCloud

# Read and prepare data
df = pd.read_csv("Data/boardgames_CLEANED.csv")

df_word = df.dropna(subset=["description"])
text = " ".join(df_word["description"].astype(str).tolist())
if len(text.strip()) > 0:
    wc = WordCloud(width=900, height=500, background_color="white", max_words=150).generate(text)
    plt.figure(figsize=(12,6))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title("WordCloud - Từ khóa trong mô tả game")
    plt.savefig("Images/wordcloud.png")
    plt.show()
else:
    print("Không có dữ liệu mô tả để tạo WordCloud.")