import mysql.connector

# CONNECTING TO MYSQL
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
    )

# INSTANTION RETURNS A CURSOR
cursor=mydb.cursor()

# EXECUTING QUERY
cursor.execute("Show databases")

# PRINTING THE RESULT
for i in cursor:
    print(i) 

# CLOSING CONNECTION
cursor.close()