import requests
from payload import *

url="http://216.10.245.166//Library/Addbook.php"
# payload_json = {
#
# "name":"Learn Appium Automation with Java",
# "isbn":"bcd1w26e6",
# "aisle":"227345",
# "author":"John foe"
# }
header= {"Content-Type" : "application/json"}       #provided in the video

print(add_payload())       #COMING FROM PAULOAD FILE

addBook_response = requests.post(url, json = add_payload(), headers = header  )
print(addBook_response.status_code)
print(addBook_response.json())
print(type(addBook_response.json()))
print(addBook_response.json()['ID'])
BookID=addBook_response.json()['ID']

#********************
print("Delete Method Operation Started")

url_delete="http://216.10.245.166//Library//DeleteBook.php"
payload_json_delete = {

"ID" : BookID   #Added book ID , pass at runtime

}


response_delete=requests.post(url_delete, json= payload_json_delete, headers=header )
print(type(response_delete.json()))
print(response_delete.status_code)
print(response_delete.text)
print(response_delete.json())
assert response_delete.json()['msg'] == 'book is successfully deleted'















