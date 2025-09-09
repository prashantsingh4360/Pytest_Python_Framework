with open('test.txt', 'r') as reader:
    reader.read()


# file=open('test.txt')   #open function used to read the file

#print(file.read(2))  # read all the content of the file

# print(file.read(5))  #read n character by passing the parameter

# print(file.readline())  #read one single line at a time
# print(file.readline())  #read the second line
# print(file.readline())  #read third line

####################################################
# #if we have 100+ line to read then use loop
# line=file.readline()
#
# while line!="":
#     print(line)
#     line = file.readline()
#
#


####################################################

# for line in file.readlines():
#     # print(line)
#     print(line)
#
#
# file.close()
