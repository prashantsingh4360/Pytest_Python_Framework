
import mysql.connector  # connection not working

print("Program started")
#Parameter required - > host, database, user, password
connection1=mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    database='pythonAutomation'
)
print(connection1.database)
print(connection1.is_connected())
print("End")