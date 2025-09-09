
class Calculator:

    num=100

    #create default constructor
    def __init__(self):
        print("Default constructor called")

    def GreetMe(self):
        print("Good Morning")

#outside the class, create the object
obj=Calculator()       #create class object
obj.GreetMe()
print(obj.num)