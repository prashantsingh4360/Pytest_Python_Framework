
import requests
import  json

response1 = requests.get('http://216.10.245.166/Library/GetBook.php',
             params={'AuthorName' : 'Rahul Shetty' },  )

print(type(response1.text))
print(response1.text)
#print(type(response1))

#Method-1, Load the response in json format
# dic_response= json.loads(response1.text)
# print(type(dic_response))
# print(dic_response)
# print(dic_response[1]['isbn'])

#Method-2, Load the response in json format
json_response= response1.json()
print(type(response1))
print(json_response[1]['isbn'])

#Check the response status code
print(response1.status_code)
assert response1.status_code ==200

#check the header of the API Response
print(response1.headers)
print(response1.headers['Content-Type'])    #print the value of the content-type
assert response1.headers['Content-Type'] == 'application/json;charset=UTF-8'    #Check the assertion

#print the book details with ISBN RGHCC
print('print the book details with ISBN JH642')
for actual_book in json_response:
    if actual_book['isbn'] == 'JH642':
        print(actual_book)
        break


expected_book = {
'book_name': 'Postman Testing',
'isbn': 'JH642',
'aisle': '1234'
}

print(actual_book == expected_book)
assert actual_book == expected_book