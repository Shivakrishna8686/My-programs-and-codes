import sqlite3 as sql
con = sql.connect(r"F:\Python Programs\hotel")
cur = con.cursor()
q = "select * from product"
cur.execute(q)
data = cur.fetchall()
title = ['pid','pname','pcost']
for i in title:
    print(i, end='\t')
print()
for i in data:
    for j in i:
        print(j,end="\t")
    print()
o = "select * from product where pid=?"
pid = int(input('Enter Product ID    : '))
cur.execute(o,(pid,))
order = cur.fetchone()
if order != None:
    pid,pname,cost = order
    print('Your product name is:',pname)
    print('Cost is             :',cost)
    qty = int(input('Enter Quantity      : '))
    bill = cost *qty
    print('Bill Amount is      :',bill)
else:
    print('Sorry...! Invalid Choice')
con.close()