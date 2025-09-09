import configparser

import pymysql


#read the property file under utile package
def getconfig():
    config=configparser.ConfigParser()
    config.read('utilities/properties.ini')
    return config

def username():
    return "prashantsingh4360"

def password():
    return "Change@1289"





#SQL Connection and method for connection
#create dictionary to store the credential details

# connect_config = {
#     'host' : getconfig()['SQL']['host'],
#     'user' : getconfig()['SQL']['user'],
#     'password' : getconfig()['SQL']['password'],
#     'database' : getconfig()['SQL']['database'],
# }


# def getConnection():
#     try:
#         connection = pymysql.connect(**connect_config)
#         print("Connected to database:", connection.db.decode())
#         return connection
#     except Exception as e:
#         print("Connection error:", e)
#     finally:
#         if 'connection' in locals() and connection.open:
#             connection.close()
#             print("Connection closed")

def getConnection():
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='root',
            database='pythonAutomation'
        )
        print("Connected to database:", connection.db.decode())
        return connection
    except Exception as e:
        print("Connection error:", e)
    finally:
        if 'connection' in locals() and connection.open:
            # connection.close()
            print("Connection closed")


def getQuery(query):
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute(query)
    row = cursor.fetchone()
    conn.close()
    return row