import pymysql

print("Program started")

try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        database='pythonAutomation'
    )
    print("Connected to database:", connection.db.decode())
except Exception as e:
    print("Connection error:", e)
finally:
    if 'connection' in locals() and connection.open:
        connection.close()
        print("Connection closed")

print("End")