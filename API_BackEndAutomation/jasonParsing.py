
import json


course = '{"name" : "RahulShetty" , "langauage" : ["java" , "Python"] }'

#Load Method parse json string and it return dictionary
dict_courses=json.loads(course)
print(type(dict_courses))        #print the data type of list
print(dict_courses)              #print the dictionary value
print(dict_courses['name'])         #print the dictionary value
print(dict_courses['langauage'])    #print language
# list_language= dict_courses['langauage']        #assign the language value in another list and print the index value
# print(list_language[1])

print(dict_courses['langauage'][1])