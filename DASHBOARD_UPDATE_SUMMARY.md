# 📊 Dashboard Board Games - 10 Biểu Đồ Bổ Sung

## Tóm Tắt Cập Nhật
Dashboard Streamlit đã được cập nhật với **10 biểu đồ mới** để phân tích sâu hơn dữ liệu board games, kèm theo các storytelling chi tiết.

---

## 🆕 10 BIỂU ĐỒ BỔ SUNG

### 1️⃣ **Top 10 Games Được Đánh Giá Cao Nhất** 🏆
- **Loại**: Bar Chart (Horizontal)
- **Dữ liệu**: Rating top 10 games
- **Storytelling**:
  - Game tốt nhất & rating của nó
  - Điểm cao/thấp trong top 10
  - Insight: Games xếp hạng cao thường được nhiều người đánh giá
- **Màu sắc**: Viridis (gradient xanh → vàng)

---

### 2️⃣ **Phân Bố Theo Số Người Chơi** 👥
- **Loại**: Horizontal Bar Chart
- **Dữ liệu**: Khoảng người chơi (min-max)
- **Storytelling**:
  - Khoảng người chơi phổ biến nhất
  - Số loại unique ranges
  - Insight: 2-4 người phổ biến, phù hợp nhóm bạn bè
- **Màu sắc**: Blues (gradient xanh nhạt → đậm)

---

### 3️⃣ **Mối Quan Hệ Lượt Đánh Giá và Rating** 💬
- **Loại**: Scatter Plot + Trendline (OLS)
- **Dữ liệu**: Usersrated vs Rating, kích thước = averageweight
- **Storytelling**:
  - Hệ số tương quan (correlation coefficient)
  - Giải thích mối liên hệ
  - Insight: Cộng đồng chọn game chất lượng cao
- **Màu sắc**: #FF6B6B (đỏ coral)

---

### 4️⃣ **Phân Bố Thời Gian Chơi Trung Bình** ⏱️
- **Loại**: Histogram + Box Plot
- **Dữ liệu**: Time_avg
- **Storytelling**:
  - Thời gian trung bình & mode
  - Khoảng min-max
  - Insight: 60-120 phút phù hợp buổi chơi thường ngày
- **Màu sắc**: #4ECDC4 (cyan)

---

### 5️⃣ **Phân Bố Độ Phức Tạp (Weight)** 🎯
- **Loại**: Histogram + Violin Plot
- **Dữ liệu**: Averageweight
- **Storytelling**:
  - Độ phức tạp trung bình & median
  - Phạm vi giá trị
  - Insight: Phần lớn game độ phức tạp trung bình, dễ tiếp cận
- **Màu sắc**: #95E1D3 (xanh lá nhạt)

---

### 6️⃣ **Top 15 Thể Loại Phổ Biến** 📂
- **Loại**: Horizontal Bar Chart
- **Dữ liệu**: Category frequencies (top 15)
- **Storytelling**:
  - Thể loại phổ biến nhất
  - Số lượng thể loại unique
  - Insight: Economic, Strategy chiếm ưu thế
- **Màu sắc**: Plasma (gradient hồng → vàng)

---

### 7️⃣ **Mối Quan Hệ Thời Gian Chơi và Rating** ⏰
- **Loại**: Scatter Plot + Trendline (OLS)
- **Dữ liệu**: Time_avg vs Rating, size = usersrated
- **Storytelling**:
  - Hệ số tương quan
  - Giải thích mối liên hệ
  - Insight: Thời gian lâu ≠ rating cao
- **Màu sắc**: #F38181 (hồng nhạt)

---

### 8️⃣ **Sự Tiến Hóa Độ Phức Tạp Qua Năm** 📊
- **Loại**: Box Plot
- **Dữ liệu**: Averageweight by yearpublished (top 10 năm)
- **Storytelling**:
  - Xu hướng độ phức tạp theo năm
  - Sự đa dạng qua các năm
  - Insight: Ngành phát triển với nhiều loại game
- **Màu sắc**: #AA96DA (tím nhạt)

---

### 9️⃣ **So Sánh Min vs Max Người Chơi** 👥
- **Loại**: Bar Chart (Stacked/Grouped)
- **Dữ liệu**: Min players, Max players, Difference
- **Storytelling**:
  - Min trung bình vs Max trung bình
  - Khả năng mở rộng trung bình
  - Insight: Games có khả năng mở rộng tốt
- **Màu sắc**: Gradient theo giá trị

---

### 🔟 **Sunburst: Thể Loại & Mức Rating** 🌅
- **Loại**: Sunburst Diagram (Hierarchical)
- **Dữ liệu**: Main category → Rating level
- **Storytelling**:
  - Cấu trúc phân tầng từ thể loại → mức rating
  - Kích thước khoảnh vùng = số lượng games
  - Màu sắc = số lượng (đậm hơn = nhiều hơn)
  - Insight: Dễ nhận thấy thể loại nào có rating cao nhất
- **Màu sắc**: YlOrRd (vàng → cam → đỏ)

---

## 📈 TỔNG HỢP 16 BIỂU ĐỒ TRONG DASHBOARD

### **6 Biểu Đồ Gốc:**
1. 📊 Tổng Quan (Metrics Card)
2. 💡 Phát Hiện Chính (Top 5 Tables)
3. 📈 Phân Bố Điểm Đánh Giá (Histogram)
4. 📉 Xu Hướng Theo Thời Gian (Line Graph)
5. 🔍 Mối Quan Hệ Độ Phức Tạp - Rating (Scatter)
6. 🔥 Ma Trận Tương Quan (Heatmap)
7. 🗺️ Phân Bố Theo Thể Loại (Treemap)
8. ☁️ Từ Khóa Phổ Biến (WordCloud)

### **10 Biểu Đồ Bổ Sung:**
9. 🏆 Top 10 Games (Bar Chart)
10. 👥 Phân Bố Số Người Chơi (Horizontal Bar)
11. 💬 Lượt Đánh Giá vs Rating (Scatter)
12. ⏱️ Phân Bố Thời Gian Chơi (Histogram + Box)
13. 🎯 Phân Bố Độ Phức Tạp (Histogram + Violin)
14. 📂 Top 15 Thể Loại (Horizontal Bar)
15. ⏰ Thời Gian Chơi vs Rating (Scatter)
16. 📊 Sự Tiến Hóa Độ Phức Tạp (Box Plot)
17. 👥 So Sánh Min vs Max Người Chơi (Bar)
18. 🌅 Sunburst: Thể Loại & Rating (Sunburst)

**Total: 16 biểu đồ phân tích toàn diện**

---

## 🎨 MÀU SẮC VÀ STYLE

- Tất cả biểu đồ sử dụng **Plotly Express** hoặc **Matplotlib + Seaborn**
- Các màu sắc được chọn để dễ phân biệt và thẩm mỹ
- Mỗi biểu đồ có **expander** chứa storytelling chi tiết
- Height đều được set để phù hợp với layout

---

## 📝 STORYTELLING TRONG MỖI BIỂU ĐỒ

Mỗi biểu đồ đều kèm theo:
- ✅ **Thống kê chính** (mean, median, correlation, etc.)
- ✅ **Giải thích hiện tượng** (Why?)
- ✅ **Insight và kết luận** (What does it mean?)
- ✅ **Business insight** (How to apply?)

---

## 🚀 CÁCH CHẠY DASHBOARD

```bash
# Activate virtual environment
cd g:\Midterm
.\venv\Scripts\Activate.ps1

# Run dashboard
streamlit run .\Visualization\dashboard.py
```

Dashboard sẽ mở ở `http://localhost:8501/`

---

## 📊 DỮ LIỆU SỬ DỤNG

- **File**: `Data/boardgames_CLEANED.csv`
- **Số records**: 11 games (sample data)
- **Cột chính**: 
  - rating, usersrated, yearpublished
  - averageweight, time_avg
  - category, mechanic, designer, publisher
  - min_players, max_players, min_time, max_time

---

## ⚙️ CÔNG NGHỆ

- **Framework**: Streamlit
- **Visualization**: Plotly Express, Matplotlib, Seaborn
- **Data Processing**: Pandas, NumPy
- **Text**: WordCloud
- **Language**: Vietnamese (Tiếng Việt)

---

## ✨ ĐIỂM NỔI BẬT

1. **Đa dạng loại biểu đồ**: Bar, Scatter, Histogram, Box, Violin, Heatmap, Treemap, Sunburst, WordCloud
2. **Tương tác cao**: Plotly charts cho phép hover, zoom, pan
3. **Responsive design**: Sử dụng `use_container_width=True`
4. **Storytelling toàn diện**: Mỗi biểu đồ có context và insight
5. **Mobile-friendly**: Layout rộng (wide mode)

---

**Last Updated**: 21/11/2025  
**Status**: ✅ Hoàn thành & Ready to Deploy
