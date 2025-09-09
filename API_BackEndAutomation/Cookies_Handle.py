import requests

#https://rahulshettyacademy.com/
#'visit-month' is February

cookie = {'visit-month' : 'February'}
response_cookie = requests.get('https://rahulshettyacademy.com/', cookies= cookie)
print(response_cookie.status_code)
# print(response_cookie.text)

#hit the API endpoint with the cookie need to pass and the endpoint provide the passed cookie as response to check
#Create new session and pass the cookies values
print("Check another example")

session_Cookie= requests.session()
session_Cookie.cookies.update({"visit-month" : 'March'})
response_cookie2 = session_Cookie.get('https://httpbin.org/cookies', cookies={"visit-year" : '2022'})
print(response_cookie2.status_code)
print(response_cookie2.text)
