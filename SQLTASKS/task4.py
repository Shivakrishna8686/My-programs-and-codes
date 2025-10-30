import sqlite3 as sql
con = sql.connect('school.db')
cur = con.cursor()
q = "create table students(sid int, sname text, s1 int, s2 int, s3 int, total int, avg real)"
cur.execute(q)
con.commit()
print('Table Created')
con.close()