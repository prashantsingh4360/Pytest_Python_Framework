str1="Prashantsingh.com"
str2="Cource"
str3="Prashantsingh"

print(str1[1])
print(str2[2:5])
print(str1+str2)
print(str3 in str1)     #substring check

split_variable=str1.split(".")      #split the string
print(split_variable)
print(split_variable[0])

str4=" great "
print(str4)
#print(str4.strip())     #trim the white spaces from star and from end
print(str4.lstrip())     #trim the white spaces from star
print(str4.rstrip())     #trim the white spaces from end
