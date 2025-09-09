import requests

#End point -Post
#Endpoint accept the parameter -> petID and file
#baseURl - "https://petstore.swagger.io/v2/"
#endpoint - "pet/{petID}}/uploadImage"
#petID= 9843217

url = "https://petstore.swagger.io/v2/pet/9843217/uploadImage"
files1 = {'file' : open('F:\\Job Change_2024\\Prashant2025\\Interview preparation_Prashant\\UploadImage.PNG', 'rb')}
respo1 = requests.post(url, files=files1)
print(respo1.status_code)
print(respo1.text)

