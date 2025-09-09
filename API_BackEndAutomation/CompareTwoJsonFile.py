import json


with open('G:\\Learning_23_Workspace\\Pycharm WorkSpace_May25\\PthonProject\\API_BackEndAutomation\\course.json') as f:
    data1=json.load(f)

with open('G:\\Learning_23_Workspace\\Pycharm WorkSpace_May25\\PthonProject\\API_BackEndAutomation\\course2.json') as f1:
    data2=json.load(f1)

    print(data1==data2)
    assert data1==data2