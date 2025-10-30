import sqlite3 as sql
con = sql.connect('school.db')
cur = con.cursor()
q = "insert into students values(?,?,?,?,?,?,?)"
sid = int(input('Enter Student ID: '))
sname = input('Enter Student Name: ')
s1 = int(input('Enter S1 Marks: '))
s2 = int(input('Enter S2 Marks: '))
s3 = int(input('Enter S3 Marks: '))
total = s1 + s2 + s3
avg = total/3
t1 = (sid,sname,s1,s2,s3,total,avg)
cur.execute(q,t1)
con.commit()
print('Record Inserted')
con.close()