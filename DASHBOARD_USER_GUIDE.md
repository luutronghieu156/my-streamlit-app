# 🎲 Board Games Analysis Dashboard - Hướng Dẫn Sử Dụng

## 📖 Giới Thiệu

Dashboard này phân tích dữ liệu **top board games** từ BoardGameGeek với **16 biểu đồ tương tác** và storytelling chi tiết cho từng biểu đồ.

---

## 🚀 Bắt Đầu Nhanh

### 1. Kích hoạt Virtual Environment
```bash
cd g:\Midterm
.\venv\Scripts\Activate.ps1
```

### 2. Chạy Dashboard
```bash
streamlit run .\Visualization\dashboard.py
```

### 3. Mở trình duyệt
- Tự động mở tại: `http://localhost:8501/`
- Hoặc nhập thủ công vào trình duyệt

---

## 📊 Cấu Trúc Dashboard

### **Phần 1: Tổng Quan (Overview)**
Hiển thị 4 metrics chính:
- 📈 Tổng số games
- ⭐ Rating trung bình
- 🎯 Độ phức tạp trung bình
- ⏱️ Thời gian chơi trung bình

### **Phần 2: Phát Hiện Chính (Key Insights)**
Bảng dữ liệu:
- Top 5 Games Được Đánh Giá Cao Nhất
- Top 5 Games Có Nhiều Lượt Đánh Giá Nhất

### **Phần 3: Biểu Đồ Phân Tích (6 gốc + 10 bổ sung)**

---

## 📈 16 BIỂU ĐỒ CHI TIẾT

### **Nhóm 1: Phân Tích Rating & Đánh Giá**

| # | Biểu Đồ | Loại | Storytelling |
|---|---------|------|--------------|
| 1 | 📊 Phân Bố Điểm Đánh Giá | Histogram | Phân bố, trung vị, độ lệch chuẩn |
| 2 | 🏆 Top 10 Games Cao Nhất | Bar Chart | Game tốt nhất, top 10 stats |
| 3 | 💬 Lượt Đánh Giá vs Rating | Scatter | Hệ số tương quan, insight cộng đồng |

### **Nhóm 2: Phân Tích Thời Gian & Độ Phức Tạp**

| # | Biểu Đồ | Loại | Storytelling |
|---|---------|------|--------------|
| 4 | 📉 Xu Hướng Theo Thời Gian | Line Graph | Xu hướng qua năm, năm tốt nhất |
| 5 | ⏱️ Phân Bố Thời Gian Chơi | Histogram | Thời gian avg/mode, khoảng giá trị |
| 6 | ⏰ Thời Gian vs Rating | Scatter | Hệ số tương quan, mối liên hệ |
| 7 | 🎯 Phân Bố Độ Phức Tạp | Histogram | Độ phức tạp avg, phạm vi |
| 8 | 🔍 Độ Phức Tạp vs Rating | Scatter | Hệ số tương quan, trend |
| 9 | 📊 Sự Tiến Hóa Độ Phức Tạp | Box Plot | Xu hướng theo năm, đa dạng |

### **Nhóm 3: Phân Tích Người Chơi & Thể Loại**

| # | Biểu Đồ | Loại | Storytelling |
|---|---------|------|--------------|
| 10 | 👥 Phân Bố Số Người Chơi | Horizontal Bar | Khoảng phổ biến, unique ranges |
| 11 | 👥 Min vs Max Người Chơi | Bar Chart | So sánh trung bình, khả năng mở rộng |
| 12 | 🗺️ Phân Bố Thể Loại | Treemap | Top 3 phổ biến, top 3 rating cao |
| 13 | 📂 Top 15 Thể Loại | Horizontal Bar | Thể loại phổ biến, xu hướng |
| 14 | 🌅 Thể Loại & Rating | Sunburst | Phân tầng, distribution visual |

### **Nhóm 4: Phân Tích Tương Quan**

| # | Biểu Đồ | Loại | Storytelling |
|---|---------|------|--------------|
| 15 | 🔥 Ma Trận Tương Quan | Heatmap | Rating vs Usersrated, Weight vs Time |
| 16 | ☁️ Từ Khóa Phổ Biến | WordCloud | Từ khóa chính, insights, ứng dụng |

---

## 🎨 Tính Năng Tương Tác

### **Plotly Charts (12 biểu đồ)**
- 🔍 **Hover**: Xem chi tiết khi di chuột
- 🔎 **Zoom**: Phóng to vào một vùng
- 📍 **Pan**: Kéo biểu đồ
- 💾 **Download**: Tải ảnh PNG
- 📌 **Highlight**: Click legend để ẩn/hiện series

### **Matplotlib Charts (3 biểu đồ)**
- 🖼️ Static image
- 📊 Heatmap, WordCloud

### **Streamlit Expanders**
- ➕ Click "📝 Phân Tích Chi Tiết" để xem storytelling
- Mỗi biểu đồ có thống kê & insight riêng

### **Data Explorer**
- 🔎 Xem 100 dòng dữ liệu chi tiết
- 📋 Scrollable table
- 🔢 Tổng số records: 11 games

---

## 💾 Dữ Liệu & Cơ Sở

### **Nguồn**: BoardGameGeek (Top Games)

### **File**: `Data/boardgames_CLEANED.csv`

### **Cột Dữ Liệu**:
```
- rank              : Xếp hạng
- name              : Tên game
- url               : Link BGG
- description       : Mô tả
- rating            : Điểm đánh giá (0-10)
- usersrated        : Số lượt đánh giá
- yearpublished     : Năm phát hành
- category          : Thể loại (comma-separated)
- mechanic          : Cơ chế chơi (comma-separated)
- designer          : Nhà thiết kế (comma-separated)
- publisher         : Nhà xuất bản (comma-separated)
- players           : Khoảng người chơi (min–max)
- playingtime       : Khoảng thời gian (min–max)
- averageweight     : Độ phức tạp (1-5)
- min_players       : Số người chơi tối thiểu
- max_players       : Số người chơi tối đa
- min_time          : Thời gian chơi tối thiểu (phút)
- max_time          : Thời gian chơi tối đa (phút)
- time_avg          : Thời gian chơi trung bình (phút)
```

### **Xử Lý Dữ Liệu**:
- Script: `Process Data/data_processing.py`
- Các bước:
  1. Loại bỏ missing values
  2. Chuẩn hóa kiểu dữ liệu
  3. Tách cột players & playingtime
  4. Tính time_avg

---

## 🛠️ Công Nghệ & Thư Viện

| Thư Viện | Phiên Bản | Mục Đích |
|----------|-----------|---------|
| streamlit | 1.51.0 | Framework dashboard |
| plotly | Latest | Biểu đồ interactive |
| pandas | Latest | Xử lý dữ liệu |
| matplotlib | Latest | Vẽ heatmap, wordcloud |
| seaborn | Latest | Styling & heatmap |
| wordcloud | Latest | Tạo word cloud |
| numpy | Latest | Tính toán numerical |

---

## 🔧 Tùy Chỉnh Dashboard

### **Thay Đổi Số Lượng Games**
File: `Visualization/dashboard.py`
```python
# Line ~350: Treemap
cat_stats = cat_stats.sort_values("count", ascending=False).head(20)  # Thay 20 → số khác
```

### **Thay Đổi Màu Sắc**
```python
color_continuous_scale="Viridis"  # Thay thành: Blues, Reds, Plasma, etc.
```

### **Thêm Biểu Đồ Mới**
Copy template từ biểu đồ hiện có và sửa:
- Data processing: `df_new = df.dropna(subset=[...])`
- Chart creation: `fig = px.scatter(...)`
- Layout: `fig.update_layout(...)`
- Display: `st.plotly_chart(fig, use_container_width=True)`

---

## 📱 Responsive Design

- ✅ **Wide mode**: Sử dụng toàn bộ chiều rộng màn hình
- ✅ **Multi-column**: Sử dụng `st.columns()` cho layout linh hoạt
- ✅ **Mobile-friendly**: Có thể xem trên điện thoại
- ✅ **High DPI**: Biểu đồ clear trên màn hình 4K

---

## ⚙️ Cấu Hình Streamlit

File: `.streamlit/config.toml` (nếu có)

```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"
```

---

## 🐛 Xử Lý Lỗi

### **Lỗi: "File not found"**
- Đảm bảo bạn trong thư mục `g:\Midterm`
- Kiểm tra đường dẫn file CSV

### **Lỗi: "Module not found"**
- Activate virtual environment
- Cài đặt dependencies: `pip install -r requirements.txt`

### **Lỗi: Dashboard chậm**
- Dữ liệu quá lớn? Giảm `@st.cache_data` timeout
- Cache không cập nhật? Xóa folder `.streamlit`

---

## 📚 Tài Liệu Tham Khảo

- **Streamlit Docs**: https://docs.streamlit.io
- **Plotly**: https://plotly.com/python/
- **BoardGameGeek**: https://boardgamegeek.com
- **Pandas**: https://pandas.pydata.org/

---

## 📝 Ghi Chú

- Dashboard sử dụng **tiếng Việt** cho tất cả labels & storytelling
- Dữ liệu sample: 11 games top rating
- Có thể mở rộng với dữ liệu lớn hơn
- Storytelling được thiết kế theo format "So What?" analysis

---

## 👨‍💻 Phát Triển Tiếp Theo

### **Ideas để cải thiện:**
1. ✨ Thêm bộ lọc (filter) tương tác
2. 📊 Export dữ liệu dạng CSV/Excel
3. 🔔 Alert khi có games mới phát hành
4. 🌐 Multi-language support
5. 📈 Predictive analytics & forecasting
6. 🎮 Recommendation system
7. 🔍 Search & filter by category/designer
8. 📱 Mobile app version

---

**Last Updated**: 21/11/2025  
**Status**: ✅ Production Ready  
**Total Charts**: 16  
**Total Insights**: 50+
