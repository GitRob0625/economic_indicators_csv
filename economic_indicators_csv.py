import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def get_input_dates():
    print("日付を入力してください：")
    dates = []
    while True:
        date = input()
        if not date:
            break
        dates.append(date.strip())
    return dates

def scrape_data(date):
    url = f"https://fx.minkabu.jp/indicators?date={date}"
    print(f"[処理開始] {date} のデータ取得中...")

    response = requests.get(url)
    if response.status_code != 200:
        print(f"[エラー] データ取得失敗: {url}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    data = []

    tables = soup.find_all("table", class_="tbl-border tbl-fixed tbl-alternate mt5 mb5")
    for table in tables:
        # 日付（曜日）取得
        caption = table.find("caption", class_="tbl__caption tlft pl10 pt5 pb5 fs-s fbd")
        date_weekday = caption.text.strip() if caption else "不明"

        #rows = table.find_all("tr")[1:]  # ヘッダー以降
        rows = table.find_all("tr")[0:]  # ヘッダー以降
        for row in rows:
            cols = row.find_all("td")

            try:
                time = cols[0].find("span").text.strip()
                indicator = cols[2].find("p", class_="flexbox__grow fbd").text.strip()
                #move = cols[3].find("span").text.strip()
                #previous = cols[4].find("span").text.strip()
                #forecast = cols[5].find("span").text.strip()
                #result = cols[6].find("span").text.strip()
                move = cols[4].find("span").text.strip()
                previous = cols[5].find("span").text.strip()
                forecast = cols[6].find("span").text.strip()
                result = cols[7].find("span").text.strip()
            except (IndexError, AttributeError):
                continue  # データ欠落はスキップ

            data.append({
                "日付（曜日）": date_weekday,
                "時間": time,
                "指標名": indicator,
                "前回ドル円変動幅": move,
                "前回（改定）": previous,
                "予想": forecast,
                "結果": result
            })

    return data

def main():
    all_data = []
    input_dates = get_input_dates()

    for date in input_dates:
        daily_data = scrape_data(date)
        all_data.extend(daily_data)

    if not all_data:
        print("[完了] 取得できるデータがありませんでした。")
        return

    df = pd.DataFrame(all_data)
    #filename = f"指標スクレイピング結果_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filename = f"{date}週.csv"
    df.to_csv(filename, index=False, encoding='utf-8-sig')
    print(f"[完了] データ取得が完了しました。CSVファイルに出力しました → {filename}")

if __name__ == "__main__":
    main()

