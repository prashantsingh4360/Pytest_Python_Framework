import requests

url="http://216.10.245.166//Library/Addbook.php"
payload_json = {

"name":"Learn Appium Automation with Java",
"isbn":"bcd126",
"aisle":"227345",
"author":"John foe"
}
header= {"Content-Type" : "application/json"}       #provided in the video

print(payload_json)

addBook_response = requests.post(url, json = payload_json, headers = header  )
print(addBook_response.status_code)
print(addBook_response.json())
print(type(addBook_response.json()))

print(addBook_response.json()['ID'])