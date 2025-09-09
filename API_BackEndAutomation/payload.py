from utilities.configuration import *

def add_payload():
    payload_json = {

        "name": "Learn Appium Automation with Java",
        "isbn": "bcd1w26e64",
        "aisle": "227345",
        "author": "John foe"
    }
    return payload_json


def buildPayLoadFromDB(query):
    tp = getQuery(query)
    addBody = {}            #Create Dictionary
    addBody['name']     = tp[0]
    addBody['isbn']     = tp[1]
    addBody['aisle']    = tp[2]
    addBody['author']   = tp[3]
    print(addBody)
    return addBody


