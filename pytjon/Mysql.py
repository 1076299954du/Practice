import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="du214147",
    auth_plugin='mysql_native_password',
    database="test"

)
mycursor = mydb.cursor()
# mycursor.execute("CREATE DATABASE mydatabase")

# mycursor.execute("ALTER TABLE customers ADD COLUMN id INT AUTO_INCREMENT PRIMARY KEY")
# mycursor.execute("CREATE TABLE table2(ID INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255),address VARCHAR(255))")
# sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
# val = [
#     ('Peter', 'Lowstreet 4'),
#     ('Amy', 'Apple st 652'),
#     ('Hannah', 'Mountain 21'),
#     ('Michael', 'Valley 345'),
#     ('Sandy', 'Ocean blvd 2'),
#     ('Betty', 'Green Grass 1'),
#     ('Richard', 'Sky st 331'),
#     ('Susan', 'One way 98'),
#     ('Vicky', 'Yellow Garden 2'),
#     ('Ben', 'Park Lane 38'),
#     ('William', 'Central st 954'),
#     ('Chuck', 'Main Road 989'),
#     ('Viola', 'Sideway 1633')
# ]
# mycursor.executemany(sql, val)

# sql1 = "INSERT INTO customers (name, address) VALUES(%s,%s)"
# val1 =("Michelle", "Blue Village")
# mycursor.execute(sql1,val1)
mycursor.execute("SELECT * FROM customers")
# mycursor.execute("SELECT name,address FROM customers")
myresult = mycursor.fetchone()
for x in myresult:
    print(x)


print(mycursor.rowcount, "record inserted.")
print("1 record inserted, ID:", mycursor.lastrowid)
