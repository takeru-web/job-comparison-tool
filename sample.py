import sqlite3

import pandas as pd

# テスト用データ

jobs=[



    {
        "name": "Aクリニック",
        "salary": 1800,

        "night_shift": False,

        "on_call": True,
        "on_call_count": 4,

        "week4": True,

        "location":"福岡",

        "start_month": "2027-04",

        "commute_time": 40,

        "memo": "訪問診療メイン"
    },

    {
        "name": "B病院",
        "salary": 2000,

        "night_shift": True,

        "on_call": False,
        "on_call_count": 0,

        "week4": False,

        "location":"熊本",

        "start_month": "2026-10",

        "commute_time": 20,

        "memo": "急性期病院"
    },

    {
        "name": "Cクリニック",
        "salary": 1600,

        "night_shift": False,

        "on_call": True,
        "on_call_count": 1,

        "week4": True,

        "location":"東京",

        "start_month": "2027-01",

        "commute_time": 60,

        "memo": "外来中心"
    },

    {
        "name": "D病院",
        "salary": 1900,

        "night_shift": False,

        "on_call": True,
        "on_call_count": 8,

        "week4": False,

        "location":"福岡",

        "start_month": "2026-12",

        "commute_time": 50,

        "memo": "救急対応あり"
    }


]

def create_database():
    """データベースを作成する"""

    conn = sqlite3.connect("jobs.db")
    
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
    name TEXT,
    salary INTEGER,
    night_shift BOOLEAN,
    on_call BOOLEAN,
    on_call_count INTEGER,
    week4 BOOLEAN,
    location TEXT,
    commute_time INTEGER,
    start_month TEXT,
    memo TEXT
    )
    """)

    return conn,cursor

def insert_jobs(conn,cursor,jobs):
    """求人データを登録する"""
    cursor.execute("DELETE FROM jobs")
    
    for job in jobs:
      
       cursor.execute("""
        INSERT INTO jobs (
        name,
        salary,
        night_shift,
        on_call,
        on_call_count,
        week4,
        location,
        commute_time,
        start_month,
        memo
         )
        
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
        job["name"],
        job["salary"],
        job["night_shift"],
        job["on_call"],
        job["on_call_count"],
        job["week4"],
        job["location"],
        job["commute_time"],
        job["start_month"],
        job["memo"]
         ))
    
    conn.commit()

def load_jobs(cursor):
   """求人データを取得する"""
   cursor.execute("""
   SELECT *
   FROM jobs
   """)
   
   rows = cursor.fetchall()

   return rows

def compare_jobs(rows):
    """比較用データを作成する"""
    compare_rows = []
   
    for row in rows:
     if row[2] == 1:
    
      night_shift_text = "有"
     else:
      night_shift_text = "無"
   
     if row[3] == 1:
    
      on_call_text = "有（月"+ str(row[4]) + "回)"
     else:
      on_call_text ="無"

     if row[5] == True:
   
       week4_text = "可"
     else:
       week4_text = "不可"

     salary_text = str(row[1]) +"万円"
     
     commute_time_text = str(row[7]) + "分"
   

     compare_rows.append(
     {
       
     "医療機関名":row[0],
     "給与": salary_text,
     "当直": night_shift_text,
     "オンコール":on_call_text,
     "週4日":week4_text,
     "就業地": row[6],
     "通勤時間": commute_time_text,
     "開始時期": row[8],
     "メモ": row[9]
     })
    
    return compare_rows

def print_compare(compare_rows):
    """比較結果を表示する"""
    
    for row in compare_rows:

     print(
        row["医療機関名"],
        row["給与"],
        row["当直"],
        row["オンコール"],
        row["週4日"],
        row["就業地"],
        row["通勤時間"],
        row["開始時期"],
        row["メモ"]
    )

def export_excel(compare_rows):
   """比較結果をExcelへ出力する"""
   
   df = pd.DataFrame(compare_rows)
   
   df.to_excel("比較表.xlsx", index=False)

# データベース作成
conn,cursor = create_database()

# データ登録
insert_jobs(conn,cursor,jobs)

# データ取得
rows = load_jobs(cursor)

# 比較データ作成
compare_rows =compare_jobs(rows)

# 表示
print_compare(compare_rows)

# Excel出力
export_excel(compare_rows)

# DB終了
conn.close()


print("比較表を出力しました")
