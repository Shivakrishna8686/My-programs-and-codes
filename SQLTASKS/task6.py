import sqlite3 as sql
con = sql.connect('school.db')
cur = con.cursor()
q = "select s1,s2,s3 from students where sid=?"
sid = int(input('Enter Student ID: '))
cur.execute(q,(sid,))
data = cur.fetchone()
if data!=None:
    s1,s2,s3 = data
    if s1<35 or s2<35 or s3<35:
        print('FAIL')
    else:
        print('PASS')
else:
    print('Sorry..! No Record Found')