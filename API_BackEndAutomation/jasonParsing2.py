
import json

#** Parse content present in json file and check the condition
with open('G:\\Learning_23_Workspace\\Pycharm WorkSpace_May25\\PthonProject\\API_BackEndAutomation\\course.json') as f:
    data=json.load(f)
    print(data['Courses'])

    #print the price when course title = RPA
    for course in data['Courses']:
        if course['title'] == "RPA":
            print(course['price'])
            assert course['price'] == 45

