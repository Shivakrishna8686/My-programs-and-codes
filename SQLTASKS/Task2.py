import sqlite3 as sql
con = sql.connect(r'F:\Python Programs\hotel')
cur = con.cursor()
q = "insert into product values(?,?,?)"
pid = int(input('Enter Product ID: '))
pname = input('Enter Product Name: ')
cost = float(input('Enter Product Cost: '))
cur.execute(q,(pid,pname,cost,))
con.commit()
print('Record inserted')
con.close()