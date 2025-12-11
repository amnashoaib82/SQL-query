import sqlite3
import pandas as pd

conn = sqlite3.connect('mavericks.db')
cursor = conn.cursor()

distinct_conferences_df = pd.read_sql_query("SELECT DISTINCT conference FROM Team;", conn)
print(distinct_conferences_df)

ordered_points_df = pd.read_sql_query("SELECT * FROM Team ORDER BY points_scored DESC;", conn)
print(ordered_points_df)

group_by_conference_df = pd.read_sql_query("""
SELECT conference, COUNT(*) AS total_teams, AVG(points_scored) AS avg_points, SUM(wins) AS total_wins
FROM Team
GROUP BY conference
ORDER BY total_wins DESC;
""", conn)
print(group_by_conference_df)

total_wins_df = pd.read_sql_query("SELECT SUM(wins) AS TotalWins, MIN(points_scored) AS MinPoints, MAX(points_scored) AS MaxPoints, AVG(points_scored) AS AvgPoints FROM Team;", conn)
print(total_wins_df)

conn.close()
