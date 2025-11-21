#!/usr/bin/env bash

# 🎲 Board Games Dashboard - Quick Start Guide

## ⚡ 5-Minute Quick Start

### Step 1️⃣: Open PowerShell
```bash
# Navigate to project
cd g:\Midterm
```

### Step 2️⃣: Activate Environment
```bash
.\venv\Scripts\Activate.ps1
```

### Step 3️⃣: Launch Dashboard
```bash
streamlit run .\Visualization\dashboard.py
```

### Step 4️⃣: Explore
- Browser automatically opens at `http://localhost:8501/`
- Scroll through 16 interactive charts
- Click expanders for storytelling
- Hover on charts for details
- Zoom, pan, download as needed

---

## 📊 What You'll See

### **Section 1: Overview Metrics** 📈
- Total Games Counter
- Average Rating
- Average Complexity
- Average Playing Time

### **Section 2: Key Insights** 💡
- Top 5 Highest Rated Games
- Top 5 Most Popular Games

### **Section 3: 16 Interactive Charts** 📊
Each chart includes:
- Beautiful visualization
- Expandable storytelling
- Statistical insights
- Business recommendations

### **Section 4: Data Explorer** 🔎
- Browse raw data
- 100 rows preview
- Full dataset information

---

## 🎨 16 Charts at a Glance

### Tier 1: Rating Analysis ⭐
```
📈 Rating Distribution     → Histogram with box plot
🏆 Top 10 Rated Games     → Horizontal bar chart
💬 Popularity vs Quality  → Scatter with trendline
```

### Tier 2: Time & Complexity 🎯
```
📉 Rating Trends          → Line chart over years
⏱️ Playing Time Pattern   → Histogram with box
⏰ Time vs Quality        → Scatter plot
🎯 Complexity Pattern     → Histogram with violin
🔍 Complexity vs Quality  → Scatter with trend
📊 Complexity Evolution   → Box plot by year
```

### Tier 3: Players & Categories 👥
```
👥 Player Distribution    → Horizontal bar
👥 Min/Max Comparison    → Grouped bar chart
🗺️ Categories            → Treemap
🌅 Category Hierarchy    → Sunburst drill-down
```

### Tier 4: Correlations 🔥
```
🔥 Correlation Matrix    → Heatmap
☁️ Description Words     → WordCloud
```

---

## 💾 Data Overview

**Dataset**: Top 11 Board Games from BoardGameGeek
- Rating Range: 8.34 - 8.71 / 10
- Complexity: 2.83 - 4.34 / 5
- Players: 1-6 (typically 2-4)
- Years: 2011 - 2023

---

## 🔧 Troubleshooting

### Dashboard won't start?
```bash
# Make sure you're in right directory
cd g:\Midterm

# Activate environment first
.\venv\Scripts\Activate.ps1

# Then run
streamlit run .\Visualization\dashboard.py
```

### Port already in use?
```bash
# Use different port
streamlit run .\Visualization\dashboard.py --server.port 8502
```

### Need to restart?
```bash
# Stop current process: Ctrl+C
# Clear cache:
rm .streamlit/cache/

# Restart
streamlit run .\Visualization\dashboard.py
```

---

## 📚 Documentation Files

Want to dive deeper?
- 📖 `DASHBOARD_USER_GUIDE.md` - Complete guide
- 📊 `CHARTS_VISUALIZATION_MAP.md` - Chart technical details
- 📝 `README.md` - Full project overview
- ✅ `PROJECT_CHECKLIST.md` - What's included

---

## 🎯 Key Features

✨ **Interactive**
- Hover for details
- Zoom & pan
- Download as image
- Legend toggles

🎨 **Beautiful**
- 8 color schemes
- Responsive design
- Professional styling
- Mobile-friendly

📊 **Comprehensive**
- 16 different charts
- 10+ chart types
- Multiple perspectives
- Storytelling included

💭 **Insightful**
- Q&A format
- Statistical metrics
- Business recommendations
- Deep analysis

---

## 💡 Usage Examples

### Finding Best Games
1. Go to "🏆 Top 10 Games" section
2. See ranking & ratings
3. Click names to see descriptions
4. Use expander for insights

### Understanding Complexity
1. Check "🎯 Phân Bố Độ Phức Tạp"
2. See distribution curve
3. Find sweet spot (3-4/5)
4. Read storytelling for reasoning

### Exploring Categories
1. Scroll to "🗺️ Phân Bố Theo Thể Loại"
2. See treemap visualization
3. Click categories to explore
4. Check storytelling for market insights

### Checking Correlations
1. Find "🔥 Ma Trận Tương Quan"
2. Look for strong correlations (red)
3. Read heatmap annotations
4. Understand relationships

---

## ⌨️ Keyboard Shortcuts

**Streamlit**:
- `R` - Rerun script
- `c` - Clear cache & rerun
- `Ctrl+C` - Stop server

**In Browser**:
- `?` - Streamlit help
- `D` - Toggle dark mode

---

## 🚀 Performance Tips

✅ **First load slower** (10-15 seconds)
✅ **Cache active** - subsequent loads instant
✅ **Data cached** - doesn't reload unless changed
✅ **Charts optimized** - renders smoothly

---

## 📱 Mobile Viewing

✅ Fully responsive
✅ Vertical layout on phone
✅ Charts still interactive
✅ All features available

---

## 🎓 Learning Path

1. **Start**: Browse overview metrics
2. **Understand**: Read key insights table
3. **Explore**: Click through charts
4. **Analyze**: Expand storytelling sections
5. **Deep Dive**: Read documentation

---

## 🔐 Data & Privacy

- Local file access only
- No internet required (after load)
- Data stored in CSV files
- No external tracking

---

## 🎁 Bonus Features

🎨 **Custom CSS**
- Professional styling
- Color-coded sections
- Responsive cards

📊 **Expander Sections**
- Hidden by default
- Saves screen space
- Click to expand

🔍 **Data Explorer**
- Browse raw data
- 100 rows preview
- Scroll-able table

---

## 📞 Need Help?

**Error Messages?**
→ Check `DASHBOARD_USER_GUIDE.md` troubleshooting

**How to customize?**
→ See `DASHBOARD_USER_GUIDE.md` customization section

**Chart explanation?**
→ Read `CHARTS_VISUALIZATION_MAP.md`

**Project overview?**
→ Check `README.md`

---

## ✅ You're Ready!

Everything is set up and ready to go! 🎉

**Next Step**: Run the dashboard!

```bash
cd g:\Midterm
.\venv\Scripts\Activate.ps1
streamlit run .\Visualization\dashboard.py
```

Enjoy exploring board games data! 🎲🎮📊

---

**Version**: 1.0  
**Last Updated**: November 21, 2025  
**Status**: ✅ Production Ready
