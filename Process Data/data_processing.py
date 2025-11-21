import pandas as pd
import numpy as np
import os


FILE_NAME = 'Data/boardgames.csv' 
df = pd.read_csv(FILE_NAME, sep=',') 
print(f"Đã tải thành công file '{FILE_NAME}'. Tổng cộng có {len(df)} hàng.")


print("\n1. XỬ LÝ DỮ LIỆU THIẾU VÀ LÀM SẠCH")
cols_to_check_empty = ['category', 'mechanic', 'designer', 'publisher']
for col in cols_to_check_empty:
    if col in df.columns:
        df[col] = df[col].replace(r'^\s*$', np.nan, regex=True)
if 'players' in df.columns:
    df['players'] = df['players'].replace('N/A–N/A', np.nan)
if 'playingtime' in df.columns:
    df['playingtime'] = df['playingtime'].replace('N/A–N/A', np.nan)
if 'averageweight' in df.columns:
    df['averageweight'] = df['averageweight'].replace(0.00, np.nan)
print("Đã thay thế các giá trị mặc định bằng NaN (Null).")

df = df.dropna(subset=["rating", "averageweight", "yearpublished"])

min_rating = df.loc[df["rating"] > 0, "rating"].min()
min_year = df.loc[df["yearpublished"] > 0, "yearpublished"].min()
min_weight = df.loc[df["averageweight"] > 0, "averageweight"].min()
df["rating"] = df["rating"].apply(lambda x: min_rating if x <= 0 else x)
df["yearpublished"] = df["yearpublished"].apply(lambda x: min_year if x <= 0 else x)
df["averageweight"] = df["averageweight"].apply(lambda x: min_weight if x <= 0 else x)




print("\n2. CHUẨN HÓA KIỂU DỮ LIỆU")
if 'rating' in df.columns:
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
if 'usersrated' in df.columns:
    df['usersrated'] = pd.to_numeric(df['usersrated'], errors='coerce')
if 'yearpublished' in df.columns:
    df['yearpublished'] = pd.to_numeric(df['yearpublished'], errors='coerce')
if 'rank' in df.columns:
    df['rank'] = pd.to_numeric(df['rank'], errors='coerce')
print("Đã chuyển đổi các cột sang kiểu SỐ.")



print("\n3. TẠO CỘT ĐẶC TRƯNG MỚI")

# Tách cột 'players'
if 'players' in df.columns:
    try:
        if df['players'].str.contains('–', na=False).any():
            split_char = '–'
        else:
            split_char = '-'
        df[['min_players', 'max_players']] = df['players'].str.split(split_char, expand=True).astype(float)
        print("Đã tạo cột 'min_players' và 'max_players'.")
    except Exception as e:
         print(f"Lỗi khi tách cột 'players': {e}")

# Tách cột 'playingtime'
if 'playingtime' in df.columns:
    try:
        if df['playingtime'].str.contains('–', na=False).any():
            split_char_time = '–'
        else:
            split_char_time = '-'
        df[['min_time', 'max_time']] = df['playingtime'].str.split(split_char_time, expand=True).astype(float)
        print("Đã tạo cột 'min_time' và 'max_time'.")
    except Exception as e:
        print(f"Lỗi khi tách cột 'playingtime': {e}")
# Tạo cột 'time_avg'        
df["time_avg"] = df[["min_time", "max_time"]].mean(axis=1)


print("\n4. HOÀN TẤT XỬ LÝ DỮ LIỆU")
CLEAN_FILE_NAME = 'Data/boardgames_CLEANED.csv'
df.to_csv(CLEAN_FILE_NAME, index=False, encoding='utf-8')
print(f"\nĐã lưu dữ liệu sạch vào file '{CLEAN_FILE_NAME}'.")