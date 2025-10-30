import pyodbc as sql
con = sql.connect(driver='Sql Server', server='LAPTOP-3GELOJ7I\SHIVASQLSERVER', database='MedPlus')
cur = con.cursor()
