import pyodbc as sql
con = sql.connect(driver='Sql Server', server='LAPTOP-3GELOJ7I\SHIVASQLSERVER', database='Amazon')
cur = con.cursor()
q1 = "insert into Trans values(?,?,?,?)"
tid = input('Enter Transaction ID: ')
cid = int(input('Enter Customer ID: '))
Ttype = input('Enter Transaction Type: ')
amt = float(input('Enter Amount: '))
t1 = (tid,cid,Ttype,amt)
if(Ttype=='D'):
    q2 = "update customer set amount= amount + ? where cid=?"
elif(Ttype=='W'):
    q2 = "update customer set amount= amount - ? where cid=?"
#  elif(Ttype=='T'):
#      cid1= int(input('Enter Recipient Customet ID: '))
#      q2 = "update customer set amount= amount - ? where cid=?"
#      q3 = "update customer set amount= amount + ? where cid=?"
cur.execute(q1,t1)
t2 = (amt,cid)
cur.execute(q2,t2)
con.commit()
con.close()