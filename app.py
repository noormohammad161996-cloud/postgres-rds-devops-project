import psycopg2

conn = psycopg2.connect(
    host="devops-db.cv626ey4ml3q.ap-south-2.rds.amazonaws.com",
    database="devopsdb",
    user="postgres",
    password="nooR214243",
    port="5432"
)

cur = conn.cursor()
cur.execute("SELECT * FROM users")

rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()