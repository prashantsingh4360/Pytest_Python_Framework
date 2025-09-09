import requests

from API_BackEndAutomation.payload import *

url="http://216.10.245.166//Library/Addbook.php"

payload_json=add_payload()

header= {"Content-Type" : "application/json"}       #provided in the video

# print(payload_json)
query = "Select * from Books where BookName != 'Appium'"
addBook_response = requests.post(url, json = buildPayLoadFromDB(query), headers = header  )
print(addBook_response.status_code)
print(addBook_response.json())
print(type(addBook_response.json()))

print(addBook_response.json()['ID'])