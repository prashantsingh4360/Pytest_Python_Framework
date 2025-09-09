import requests
from utilities.configuration import *

#Authentication and session manager
#Session Manager - store the authentication details

session1=requests.session()
session1.auth = auth=(username(),password())

url="https://api.github.com/user"

github_response= session1.get(url,verify=False,)
print(username())
print(password())
print(github_response.status_code)
print(github_response.text)
print(github_response.json())