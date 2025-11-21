import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from wordcloud import WordCloud

# Import 10 new chart functions
from top10_games import plot_top10_games
from player_distribution import plot_player_distribution
from usersrated_vs_rating import plot_usersrated_vs_rating
from time_distribution import plot_time_distribution
from weight_distribution import plot_weight_distribution
from top_categories import plot_top_categories
from time_vs_rating import plot_time_vs_rating
from weight_evolution import plot_weight_evolution
from minmax_players import plot_minmax_players
from bokeh_interactive import plot_bokeh_interactive

# Page configuration
st.set_page_config(page_title="Board Games Analysis", layout="wide", page_icon="🎲")

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 2rem;
        color: #ff7f0e;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    # Đường dẫn từ Visualization lên MIDTERM rồi vào Data
    import os
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    csv_path = os.path.join(parent_dir, "Data", "boardgames_CLEANED.csv")
    df = pd.read_csv(csv_path)
    return df

df = load_data()

df = load_data()

# Header
st.markdown('<h1 class="main-header">🎲 Phân Tích Dữ Liệu Board Games</h1>', unsafe_allow_html=True)

# Overview metrics
st.markdown('<h2 class="section-header">📊 Tổng Quan</h2>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Tổng số games", f"{len(df):,}")
with col2:
    avg_rating = df["rating"].mean()
    st.metric("Rating trung bình", f"{avg_rating:.2f}")
with col3:
    avg_weight = df["averageweight"].mean()
    st.metric("Độ phức tạp TB", f"{avg_weight:.2f}")
with col4:
    avg_time = df["time_avg"].mean()
    st.metric("Thời gian chơi TB", f"{avg_time:.0f} phút")

# Key insights
st.markdown('<h2 class="section-header">💡 Phát Hiện Chính</h2>', unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    top_rated = df.nlargest(5, "rating")[["name", "rating", "yearpublished"]]
    st.subheader("Top 5 Games Được Đánh Giá Cao Nhất")
    st.dataframe(top_rated, hide_index=True, use_container_width=True)

with col2:
    most_rated = df.nlargest(5, "usersrated")[["name", "usersrated", "rating"]]
    st.subheader("Top 5 Games Có Nhiều Lượt Đánh Giá Nhất")
    st.dataframe(most_rated, hide_index=True, use_container_width=True)

# Histogram
st.markdown('<h2 class="section-header">📈 Phân Bố Điểm Đánh Giá</h2>', unsafe_allow_html=True)
df_hist = df.dropna(subset=["rating"])
fig_hist = px.histogram(df_hist, x="rating", nbins=30,
    title="Phân bố điểm đánh giá (Rating)",
    marginal="box",
    hover_data=df_hist.columns,
    color_discrete_sequence=["skyblue"])
fig_hist.update_layout(bargap=0.05, height=500)
st.plotly_chart(fig_hist, use_container_width=True)

with st.expander("📝 Phân Tích Chi Tiết"):
    st.write(f"""
    - **Phân bố**: Điểm rating tập trung chủ yếu trong khoảng {df_hist['rating'].quantile(0.25):.2f} - {df_hist['rating'].quantile(0.75):.2f}
    - **Trung vị**: {df_hist['rating'].median():.2f}
    - **Độ lệch chuẩn**: {df_hist['rating'].std():.2f}
    - **Nhận xét**: Phân bố nghiêng về phía điểm cao, cho thấy đa số games được đánh giá tích cực
    """)

# Line graph
st.markdown('<h2 class="section-header">📉 Xu Hướng Theo Thời Gian</h2>', unsafe_allow_html=True)
df_line = df.dropna(subset=["rating", "yearpublished"])
rating_by_year = df_line.groupby("yearpublished", as_index=False)["rating"].mean()
fig_line = px.line(rating_by_year, x="yearpublished", y="rating",
                  title="Xu hướng điểm đánh giá trung bình theo năm", markers=True)
fig_line.update_traces(line=dict(color="orange"))
fig_line.update_layout(height=500)
st.plotly_chart(fig_line, use_container_width=True)

with st.expander("📝 Phân Tích Chi Tiết"):
    recent_years = rating_by_year[rating_by_year['yearpublished'] >= 2010]
    st.write(f"""
    - **Xu hướng gần đây**: Rating trung bình từ 2010 đến nay: {recent_years['rating'].mean():.2f}
    - **Năm có rating cao nhất**: {rating_by_year.loc[rating_by_year['rating'].idxmax(), 'yearpublished']:.0f} ({rating_by_year['rating'].max():.2f} điểm)
    - **Nhận xét**: Chất lượng board games có xu hướng cải thiện theo thời gian, đặc biệt từ những năm 2000
    """)

# Scatter plot
st.markdown('<h2 class="section-header">🔍 Mối Quan Hệ Độ Phức Tạp - Rating</h2>', unsafe_allow_html=True)
df_scatter = df.dropna(subset=["averageweight", "rating"])
fig_scatter = px.scatter(df_scatter, x="averageweight", y="rating",
    color="yearpublished", hover_data=["name"],
    trendline="ols",
    title="Độ phức tạp (averageweight) vs Rating")
fig_scatter.update_layout(height=500)
st.plotly_chart(fig_scatter, use_container_width=True)

with st.expander("📝 Phân Tích Chi Tiết"):
    corr = df_scatter[["averageweight", "rating"]].corr().iloc[0, 1]
    st.write(f"""
    - **Hệ số tương quan**: {corr:.3f}
    - **Nhận xét**: {'Có mối quan hệ thuận chiều yếu' if corr > 0 else 'Có mối quan hệ nghịch chiều'} giữa độ phức tạp và rating
    - **Kết luận**: Games phức tạp hơn có xu hướng được đánh giá cao hơn, nhưng không phải yếu tố quyết định duy nhất
    """)

# Heatmap
st.markdown('<h2 class="section-header">🔥 Ma Trận Tương Quan</h2>', unsafe_allow_html=True)
corr_cols = ["rating", "usersrated", "averageweight", "time_avg", "yearpublished"]
df_corr = df[corr_cols].dropna()
corr = df_corr.corr()

fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax, 
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
ax.set_title("Heatmap tương quan giữa các biến số", fontsize=16, pad=20)
st.pyplot(fig)

with st.expander("📝 Phân Tích Chi Tiết"):
    st.write("""
    - **Rating vs Usersrated**: Tương quan cao cho thấy games phổ biến thường được đánh giá tốt
    - **Rating vs Averageweight**: Tương quan dương nhẹ - games phức tạp hơn có xu hướng rating cao hơn
    - **Time_avg vs Averageweight**: Games phức tạp thường cần thời gian chơi lâu hơn
    - **Yearpublished**: Tương quan yếu với các biến khác - xu hướng thay đổi theo thời gian không quá rõ rệt
    """)

# Treemap
st.markdown('<h2 class="section-header">🗺️ Phân Bố Theo Thể Loại</h2>', unsafe_allow_html=True)
df["main_category"] = df["category"].fillna("Unknown").astype(str).apply(
    lambda s: s.split(",")[0].strip() if s else "Unknown"
)
cat_stats = df.groupby("main_category", as_index=False).agg(
    count=("name","count"), avg_rating=("rating","mean"))
cat_stats = cat_stats.sort_values("count", ascending=False).head(20)

fig_treemap = px.treemap(cat_stats, path=["main_category"], values="count",
    color="avg_rating", color_continuous_scale="RdYlGn",
    title="Treemap: Top 20 Thể loại và Rating trung bình")
fig_treemap.update_layout(height=600)
st.plotly_chart(fig_treemap, use_container_width=True)

with st.expander("📝 Phân Tích Chi Tiết"):
    top_cat = cat_stats.nlargest(3, "count")
    best_rated_cat = cat_stats.nlargest(3, "avg_rating")
    st.write(f"""
    **Top 3 thể loại phổ biến nhất:**
    - {top_cat.iloc[0]['main_category']}: {top_cat.iloc[0]['count']} games
    - {top_cat.iloc[1]['main_category']}: {top_cat.iloc[1]['count']} games
    - {top_cat.iloc[2]['main_category']}: {top_cat.iloc[2]['count']} games
    
    **Top 3 thể loại được đánh giá cao nhất:**
    - {best_rated_cat.iloc[0]['main_category']}: {best_rated_cat.iloc[0]['avg_rating']:.2f} sao
    - {best_rated_cat.iloc[1]['main_category']}: {best_rated_cat.iloc[1]['avg_rating']:.2f} sao
    - {best_rated_cat.iloc[2]['main_category']}: {best_rated_cat.iloc[2]['avg_rating']:.2f} sao
    """)

# WordCloud
st.markdown('<h2 class="section-header">☁️ Từ Khóa Phổ Biến</h2>', unsafe_allow_html=True)
df_word = df.dropna(subset=["description"])
text = " ".join(df_word["description"].astype(str).tolist())

if len(text.strip()) > 0:
    wc = WordCloud(width=1200, height=600, background_color="white", 
                   max_words=150, colormap="viridis").generate(text)
    
    fig, ax = plt.subplots(figsize=(16, 8))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    ax.set_title("WordCloud - Từ khóa trong mô tả game", fontsize=20, pad=20)
    st.pyplot(fig)
    
    with st.expander("📝 Phân Tích Chi Tiết"):
        st.write("""
        - **Từ khóa chính**: Phản ánh các chủ đề và cơ chế game phổ biến
        - **Insights**: Các từ xuất hiện nhiều cho thấy xu hướng thiết kế và theme được ưa chuộng
        - **Ứng dụng**: Nhà phát triển có thể tham khảo để hiểu thị trường và người chơi quan tâm đến gì
        """)
else:
    st.warning("Không có dữ liệu mô tả để tạo WordCloud.")

# ========== 10 BIỂU ĐỒ BỔ SUNG ==========

# Biểu đồ 1: Top 10 Games Được Đánh Giá Cao Nhất
st.markdown('<h2 class="section-header">🏆 Top 10 Games Được Đánh Giá Cao Nhất</h2>', unsafe_allow_html=True)
fig_top10 = plot_top10_games()
st.plotly_chart(fig_top10, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    top_10_rated = df.nlargest(10, "rating")[["name", "rating", "usersrated"]].reset_index(drop=True)
    st.write(f"""
    - **Game tốt nhất**: {top_10_rated.iloc[0]['name']} với rating {top_10_rated.iloc[0]['rating']:.2f}
    - **Điểm cao nhất**: {top_10_rated['rating'].max():.2f}
    - **Điểm thấp nhất trong top 10**: {top_10_rated['rating'].min():.2f}
    - **Nhận xét**: Những games được xếp hạng cao nhất thường được nhiều người chơi đánh giá
    """)

# Biểu đồ 2: Phân Bố Số Người Chơi
st.markdown('<h2 class="section-header">👥 Phân Bố Theo Số Người Chơi</h2>', unsafe_allow_html=True)
fig_players = plot_player_distribution()
st.plotly_chart(fig_players, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    df_players_temp = df.dropna(subset=["min_players", "max_players"])
    df_players_temp["player_range"] = df_players_temp.apply(lambda x: f"{int(x['min_players'])}-{int(x['max_players'])}", axis=1)
    player_dist = df_players_temp["player_range"].value_counts().head(15)
    most_common = player_dist.idxmax()
    st.write(f"""
    - **Khoảng người chơi phổ biến nhất**: {most_common} với {player_dist.max()} games
    - **Tổng unique khoảng**: {len(player_dist)} loại
    - **Nhận xét**: Phần lớn games thiết kế cho 2-4 người chơi, phù hợp với nhóm bạn bè
    """)

# Biểu đồ 3: Mối Quan Hệ Usersrated vs Rating
st.markdown('<h2 class="section-header">💬 Mối Quan Hệ Lượt Đánh Giá và Rating</h2>', unsafe_allow_html=True)
fig_rating_users = plot_usersrated_vs_rating()
st.plotly_chart(fig_rating_users, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    df_rating_users = df.dropna(subset=["usersrated", "rating"])
    corr_ur = df_rating_users[["usersrated", "rating"]].corr().iloc[0, 1]
    st.write(f"""
    - **Hệ số tương quan**: {corr_ur:.3f} (tương quan mạnh)
    - **Giải thích**: Games phổ biến (nhiều lượt đánh giá) thường có rating cao
    - **Insight**: Cộng đồng người chơi có sở thích chung - chọn những game tốt chất lượng cao
    """)

# Biểu đồ 4: Phân Bố Thời Gian Chơi
st.markdown('<h2 class="section-header">⏱️ Phân Bố Thời Gian Chơi Trung Bình</h2>', unsafe_allow_html=True)
fig_time_dist = plot_time_distribution()
st.plotly_chart(fig_time_dist, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    df_time = df.dropna(subset=["time_avg"])
    st.write(f"""
    - **Thời gian trung bình**: {df_time['time_avg'].mean():.0f} phút
    - **Thời gian phổ biến nhất**: {df_time['time_avg'].mode()[0]:.0f} phút
    - **Khoảng**: {df_time['time_avg'].min():.0f} - {df_time['time_avg'].max():.0f} phút
    - **Nhận xét**: Đa số games có thời gian chơi từ 60-120 phút, phù hợp với buổi chơi thường ngày
    """)

# Biểu đồ 5: Phân Bố Độ Phức Tạp (Weight)
st.markdown('<h2 class="section-header">🎯 Phân Bố Độ Phức Tạp (Weight)</h2>', unsafe_allow_html=True)
fig_weight = plot_weight_distribution()
st.plotly_chart(fig_weight, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    df_weight = df.dropna(subset=["averageweight"])
    st.write(f"""
    - **Độ phức tạp trung bình**: {df_weight['averageweight'].mean():.2f}/5.0
    - **Trung vị**: {df_weight['averageweight'].median():.2f}
    - **Phạm vi**: {df_weight['averageweight'].min():.2f} - {df_weight['averageweight'].max():.2f}
    - **Nhận xét**: Phần lớn games có độ phức tạp trung bình, dễ tiếp cận với người chơi mới
    """)

# Biểu đồ 6: Top 15 Thể Loại Phổ Biến
st.markdown('<h2 class="section-header">📂 Top 15 Thể Loại Phổ Biến</h2>', unsafe_allow_html=True)
fig_cat = plot_top_categories()
st.plotly_chart(fig_cat, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    df_cat = df.dropna(subset=["category"])
    categories = df_cat["category"].str.split(", ").explode().value_counts().head(15)
    st.write(f"""
    - **Thể loại phổ biến nhất**: {categories.index[0]} ({categories.values[0]} games)
    - **Thể loại đa dạng nhất**: Dataset chứa {len(df_cat['category'].str.split(', ').explode().unique())} thể loại khác nhau
    - **Nhận xét**: Thể loại như Economic, Strategy chiếm ưu thế, cho thấy sự chuyên biệt hóa của board games
    """)

# Biểu đồ 7: Rating vs Thời Gian Chơi
st.markdown('<h2 class="section-header">⏰ Mối Quan Hệ Thời Gian Chơi và Rating</h2>', unsafe_allow_html=True)
fig_time_rating = plot_time_vs_rating()
st.plotly_chart(fig_time_rating, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    df_time_rating = df.dropna(subset=["time_avg", "rating"])
    corr_tr = df_time_rating[["time_avg", "rating"]].corr().iloc[0, 1]
    st.write(f"""
    - **Hệ số tương quan**: {corr_tr:.3f}
    - **Giải thích**: {'Có mối liên hệ' if abs(corr_tr) > 0.3 else 'Hầu như không có mối liên hệ'} giữa thời gian chơi và rating
    - **Insight**: Thời gian chơi lâu không phải yếu tố chính ảnh hưởng đến đánh giá
    """)

# Biểu đồ 8: Box Plot Độ Phức Tạp Theo Năm (Top 10 Năm)
st.markdown('<h2 class="section-header">📊 Sự Tiến Hóa Độ Phức Tạp Qua Năm</h2>', unsafe_allow_html=True)
fig_weight_year = plot_weight_evolution()
st.plotly_chart(fig_weight_year, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    st.write(f"""
    - **Xu hướng**: Độ phức tạp có sự thay đổi qua các năm
    - **Ghi chú**: Các năm gần đây có sự đa dạng hơn trong độ phức tạp game
    - **Kết luận**: Ngành công nghiệp board games đang phát triển với nhiều loại game cho mọi đối tượng
    """)

# Biểu đồ 9: Bar Chart So Sánh Min vs Max Người Chơi
st.markdown('<h2 class="section-header">👥 So Sánh Min vs Max Người Chơi</h2>', unsafe_allow_html=True)
fig_players_comp = plot_minmax_players()
st.plotly_chart(fig_players_comp, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    df_players_stats = df.dropna(subset=["min_players", "max_players"])
    avg_min = df_players_stats["min_players"].mean()
    avg_max = df_players_stats["max_players"].mean()
    st.write(f"""
    - **Min trung bình**: {avg_min:.1f} người
    - **Max trung bình**: {avg_max:.1f} người
    - **Mở rộng trung bình**: {avg_max - avg_min:.1f} người
    - **Nhận xét**: Games có khả năng mở rộng tốt, cho phép nhiều người tham gia hơn
    """)

# Biểu đồ 10: Plotly 3D Interactive - Rating vs Complexity vs Popularity
st.markdown('<h2 class="section-header">📊 Plotly 3D Interactive: Rating vs Complexity vs Popularity</h2>', unsafe_allow_html=True)
bokeh_fig = plot_bokeh_interactive()
st.plotly_chart(bokeh_fig, use_container_width=True)
with st.expander("📝 Phân Tích Chi Tiết"):
    st.write(f"""
    - **Trục X**: Độ phức tạp (Average Weight) - càng sang phải càng phức tạp
    - **Trục Y**: Điểm đánh giá (Rating) - càng lên cao càng chất lượng
    - **Trục Z**: Số lượng người đánh giá - càng cao càng nhiều người chơi
    - **Màu sắc**: Gradient từ xanh (rating thấp) → vàng (rating cao)
    - **Tương tác**: Drag để xoay, scroll để zoom, hover để xem chi tiết
    - **Insights**: Hầu hết games tập trung vào vùng complexity 3-4, rating 8+, và được nhiều người đánh giá
    """)



# Data explorer
st.markdown('<h2 class="section-header">🔎 Khám Phá Dữ Liệu</h2>', unsafe_allow_html=True)
with st.expander("Xem dữ liệu chi tiết"):
    st.dataframe(df.head(100), use_container_width=True)
    st.info(f"Hiển thị 100 dòng đầu tiên. Tổng số: {len(df)} games")

# Footer
st.markdown("---")
st.markdown("""

""", unsafe_allow_html=True)
