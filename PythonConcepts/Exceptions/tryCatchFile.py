
try:
    with open('test1.txt', 'r') as reader:
        print(reader.read())
        print("try method executed")


except Exception as e:
    print(e)
    print("Catch method executed")

finally:
    print("finally block executed")