import sqlite3

import pandas as pd

hope={
   "salary":1800,
   "night_shift":False,
   "location":"福岡",
   "week4":True,
}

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

def  create_database():
   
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
    
    print("テーブル作成完了")

    return conn,cursor

def insert_jobs(conn,cursor):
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
   
   cursor.execute("""
   SELECT *
   FROM jobs
   """)
   
   rows = cursor.fetchall()

   return rows

def compare_jobs(rows):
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
   
    print(
        row[0],
        salary_text,
        night_shift_text,
        on_call_text,
        commute_time_text,
        row[8],
        row[9]
    )
    compare_rows.append(
    {
       
    "医療機関名":row[0],
    "給与": salary_text,
    "当直": night_shift_text,
    "オンコール":on_call_text,
    "週4日":week4_text,
    "就業地": row[6],
    "通勤時間": row[7],
    "開始時期": row[8],
    "メモ": row[9]
    })

    return compare_rows

best_score=0
best_hospital=""

results=[]

for job in jobs:

    score=0

    reasons =[]

    if job["salary"]>=hope["salary"]:
       score +=2
       reasons.append("年収1800万円以上")

    if job["night_shift"]==hope["night_shift"]:
        score +=2
        reasons.append("当直なし")

    if job["location"]==hope["location"]:
       score +=1
       reasons.append("希望勤務地")

    if job["week4"]==hope["week4"]:
       score +=2
       reasons.append("週4勤務可能")
    

    print("-------")
    print("医療機関名:",job["name"])
    print("年収:", job["salary"], "万円")
    print("当直あり:", job["night_shift"])
    print("就業地:", job["location"])
    print("週4勤務:", job["week4"])
    print("スコア",score)
    if score >=6:
       rank="高"
    elif score >=4:
       rank="中"
    else:
       rank="低"
    print("おすすめ度",rank)
    print("評価理由:", reasons)

    if score>best_score:
       best_score=score
       best_hospital=job["name"]
       
    results.append({"name":job["name"],
                "score":score,
                "reasons":reasons

})
       
print("==========")
print("一番おすすめ")
print(best_hospital)
print(best_score)
sorted_results = sorted(results, key=lambda x: x["score"], reverse=True)
print("ランキング")
rank_number=1

for result in sorted_results:

    print("------------")
    print(rank_number,"位")
    print("医療機関",result["name"])
    print("スコア",result["score"])
    
    print("評価理由")  
   
    for reason in result["reasons"]:
        print("・",reason)

    rank_number+=1

print("名前 年収 当直 OC 通勤")

print("SQL勉強ブランチ")

conn,cursor = create_database()

insert_jobs(conn,cursor)

rows = load_jobs(cursor)

compare_rows =compare_jobs(rows)

print(compare_rows)


import pandas as pd

df = pd.DataFrame(compare_rows)

df.to_excel("比較表.xlsx", index=False)

print("Excel出力完了")

conn.commit()


print("求人登録完了")
