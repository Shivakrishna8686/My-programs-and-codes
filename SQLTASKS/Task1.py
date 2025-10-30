import sqlite3 as sql
con = sql.connect('hotel')
cur = con.cursor()
q = "create table product (pid int, pname text, cost real)"
cur.execute(q)
con.commit()
con.close()