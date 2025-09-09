
import json

#** Parse content present in json file
with open('G:\\Learning_23_Workspace\\Pycharm WorkSpace_May25\\PthonProject\\API_BackEndAutomation\\course2.json') as f:
    data=json.load(f)
    print(type(data))
    print(data)
#print second course
print(data['Courses'][1]['title'])      #print course second - title
print(data['dashboard']['website'])     #print dashboard - website value