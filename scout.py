# FRC scouting database
# Run: python scout.py

import os
import psycopg

DB_URL = os.environ.get("DATABASE_URL", "postgresql://scout:scout@127.0.0.1:5432/scouting")

conn = psycopg.connect(DB_URL)

conn.execute("""
CREATE TABLE IF NOT EXISTS matches (
    id SERIAL PRIMARY KEY,
    event TEXT,
    match_num INTEGER,
    team INTEGER,
    auto_pts INTEGER,
    teleop_pts INTEGER,
    endgame TEXT,
    notes TEXT
)
""")
conn.commit()

# points for each endgame option (change these for this year's game)
TOTAL = """
    auto_pts + teleop_pts +
    CASE endgame WHEN 'climb' THEN 10 WHEN 'park' THEN 2 ELSE 0 END
""" #i played SQL mystery couldn't figure it out and had claude write the SQL


def add_match():
    event = input("Event: ")

    while True:
        team = input("Team #: ")
        try:
            team = int(team)
            break
        except ValueError:
            print("bad team number try again")
    while True:
            match_num = input("Match #: ")
            try:
                match_num = int(match_num)
                break
            except ValueError:
                print("bad match number try again")

    while True:
        auto_pts = input("Auto points: ")
        try:
            auto_pts = int(auto_pts)
            break
        except ValueError:
            print("bad points # try again")
    while True:
        teleop_pts = input("Teleop points: ")
        try:
            teleop_pts = int(teleop_pts   )
            break
        except ValueError:
            print("bad team number try again")
    endgame = input("Endgame (none/park/climb): ").lower()
    notes = input("Notes: ")

    conn.execute(
        "INSERT INTO matches (event, match_num, team, auto_pts, teleop_pts, endgame, notes) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (event, match_num, team, auto_pts, teleop_pts, endgame, notes),
    )
    conn.commit()
    print("Saved!")


def show_all():
    rows = conn.execute(
        "SELECT id, event, match_num, team, auto_pts, teleop_pts, endgame, notes "
        "FROM matches ORDER BY match_num"
    ).fetchall()
    for row in rows:
        print(row)


def show_team():
    team = int(input("Team #: "))
    rows = conn.execute(
        f"SELECT match_num, auto_pts, teleop_pts, endgame, notes, {TOTAL} "
        "FROM matches WHERE team = %s ORDER BY match_num",
        (team,),
    ).fetchall()
    for row in rows:
        print(f"Match {row[0]}: auto {row[1]}, teleop {row[2]}, endgame {row[3]}, "
              f"total {row[5]} - {row[4]}")


def rankings():
    rows = conn.execute(
        f"SELECT team, COUNT(*), ROUND(AVG({TOTAL}), 1) AS avg_total "
        "FROM matches GROUP BY team ORDER BY avg_total DESC"
    ).fetchall()
    place = 1
    for row in rows:
        print(f"{place}. Team {row[0]} - avg {row[2]} pts ({row[1]} matches)")
        place += 1


while True:
    print("\n1. Add match")
    print("2. Show all matches")
    print("3. Look up a team")
    print("4. Rankings")
    print("5. Quit")
    choice = input("> ")

    if choice == "1":
        add_match()
    elif choice == "2":
        show_all()
    elif choice == "3":
        show_team()
    elif choice == "4":
        rankings()
    elif choice == "5":
        break

conn.close()
