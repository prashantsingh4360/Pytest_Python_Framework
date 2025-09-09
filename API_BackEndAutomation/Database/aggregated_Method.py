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
    curser1=connection.cursor()
    curser1.execute('Select * from CustomerInfo')
    #print(curser1.fetchall())

    all_row=curser1.fetchall()
    sum=0
    for row in all_row:
        print(row[2])
        sum=sum+row[2]

    print(sum)




except Exception as e:
    print("Connection error:", e)
finally:
    if 'connection' in locals() and connection.open:
        connection.close()
        print("Connection closed")

print("End")