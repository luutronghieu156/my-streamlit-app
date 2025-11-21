import requests
import csv
from bs4 import BeautifulSoup
import time
import re
import json

def scrape_list_page(page_url, headers):
    """
    Bước 1: Crawl trang danh sách để lấy thông tin cơ bản và URL chi tiết.
    """
    print(f"Đang tải trang danh sách: {page_url}")
    try:
        response = requests.get(page_url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table', id='collectionitems')
        
        if not table:
            print("Lỗi: Không tìm thấy bảng (id='collectionitems').")
            return []

        game_rows = table.find_all('tr', id=lambda x: x and x.startswith('row_'))
        
        games_data = []
        for row in game_rows:
            try:
                rank_cell = row.find('td', class_='collection_rank')
                rank = rank_cell.get_text(strip=True) if rank_cell else 'N/A'
                
                name_cell = row.find('td', class_='collection_objectname')
                if not name_cell:
                    continue
                
                title_tag = name_cell.find('a', class_='primary')
                title = title_tag.get_text(strip=True) if title_tag else 'N/A'
                detail_url = ("https://boardgamegeek.com" + title_tag['href']) if title_tag else 'N/A'
                
                year_tag = name_cell.find('span', class_='smallerfont')
                year = year_tag.get_text(strip=True).strip('()') if year_tag else 'N/A'
                
                desc_tag = name_cell.find('p', class_='smallefont')
                description = desc_tag.get_text(strip=True) if desc_tag else 'N/A'

                rating_cells = row.find_all('td', class_='collection_bggrating')
                if len(rating_cells) == 3:
                    avg_rating = rating_cells[1].get_text(strip=True)
                    num_voters = rating_cells[2].get_text(strip=True)
                else:
                    avg_rating, num_voters = 'N/A', 'N/A'
                
                games_data.append({
                    'rank': rank,
                    'url': detail_url,
                    'name': title,
                    'description': description,
                    'rating': avg_rating,
                    'usersrated': num_voters,
                    'yearpublished': year,
                })
            except Exception as e:
                print(f"Lỗi khi xử lý 1 hàng trong danh sách: {e}")
        
        print(f"Đã lấy được {len(games_data)} game từ trang danh sách.")
        return games_data
        
    except requests.exceptions.RequestException as e:
        print(f"Lỗi khi tải trang danh sách: {e}")
        return []

def scrape_detail_page(game_data, headers):
    """
    Bước 2: Crawl trang chi tiết để lấy thông tin còn thiếu.
    """
    url = game_data.get('url')
    if url == 'N/A':
        return game_data
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        script_content = soup.find('script', string=re.compile(r"GEEK\.geekitemPreload"))
        
        if not script_content:
            print(f"  [Lỗi] Không tìm thấy dữ liệu GEEK.geekitemPreload cho game: {game_data['name']}")
            return game_data

        json_match = re.search(r"GEEK\.geekitemPreload = (\{.*?\});", script_content.string)
        
        if not json_match:
            print(f"  [Lỗi] Không trích xuất được JSON từ script cho game: {game_data['name']}")
            return game_data
            
        json_data_str = json_match.group(1)
        data = json.loads(json_data_str)
        item = data.get('item', {})
        links = item.get('links', {})
        
        game_data['category'] = ", ".join([link['name'] for link in links.get('boardgamecategory', [])])
        game_data['mechanic'] = ", ".join([link['name'] for link in links.get('boardgamemechanic', [])])
        game_data['designer'] = ", ".join([link['name'] for link in links.get('boardgamedesigner', [])])
        game_data['publisher'] = ", ".join([link['name'] for link in links.get('boardgamepublisher', [])])
        game_data['players'] = f"{item.get('minplayers', 'N/A')}–{item.get('maxplayers', 'N/A')}"
        game_data['playingtime'] = f"{item.get('minplaytime', 'N/A')}–{item.get('maxplaytime', 'N/A')}"
        
        weight_data = item.get('stats', {}).get('avgweight', 0)
        try:
            numeric_weight = float(weight_data)
            game_data['averageweight'] = f"{numeric_weight:.2f}"
        except ValueError:
            game_data['averageweight'] = "0.00"

        return game_data
        
    except requests.exceptions.RequestException as e:
        print(f"  [Lỗi] Không tải được trang chi tiết {url}: {e}")
        return game_data
    except json.JSONDecodeError:
        print(f"  [Lỗi] Không phân tích được JSON cho {url}")
        return game_data
    except Exception as e:
        print(f"  [Lỗi] Lỗi không xác định khi crawl {url}: {e}")
        return game_data


def main():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    FIELDNAMES = [
        'rank', 'name', 'url', 'description', 'rating', 'usersrated', 
        'yearpublished', 'category', 'mechanic', 'designer', 'publisher', 
        'players', 'playingtime', 'averageweight'
    ]
    
    
    NUM_PAGES_TO_CRAWL = 5 

    print(f"BẮT ĐẦU QUÁ TRÌNH CRAWL {NUM_PAGES_TO_CRAWL} TRANG...")
    
    all_games_from_all_pages = [] 

    
    for page in range(1, NUM_PAGES_TO_CRAWL + 1):
        if page == 1:
            page_url = "https://boardgamegeek.com/browse/boardgame"
        else:
            page_url = f"https://boardgamegeek.com/browse/boardgame/page/{page}"
        
        print(f"\n--- Đang lấy danh sách từ Trang {page} ---")
        games_from_one_page = scrape_list_page(page_url, headers)
        
        if not games_from_one_page:
            print(f"Không tìm thấy game nào ở trang {page}, có thể đã hết trang.")
            break 
            
        all_games_from_all_pages.extend(games_from_one_page)
        
       
        time.sleep(1) 
    
    print(f"\n========================================================")
    print(f"Đã lấy xong danh sách. Tổng cộng có: {len(all_games_from_all_pages)} game.")
    print("Bắt đầu crawl trang chi tiết (Việc này sẽ mất thời gian)...")
    print(f"========================================================\n")

    all_detailed_data = [] 

    
    total_games = len(all_games_from_all_pages)
    for i, basic_data in enumerate(all_games_from_all_pages):
        
        print(f"Đang crawl game {i+1}/{total_games}: {basic_data['name']}")
        
        detailed_data = scrape_detail_page(basic_data, headers)
        all_detailed_data.append(detailed_data)
        
       
        time.sleep(1.5) 

    
    output_file = "Data/boardgames.csv"
    print(f"\n--- Đã crawl xong. Đang lưu vào file {output_file} ---")
    
    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=FIELDNAMES)
            writer.writeheader()
            
            for game in all_detailed_data:
                writer.writerow(game)
                
        print(f"Hoàn tất! Đã lưu {len(all_detailed_data)} game vào '{output_file}'.")
        
    except IOError as e:
        print(f"Lỗi khi ghi file CSV: {e}")

if __name__ == "__main__":
    main()