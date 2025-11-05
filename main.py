string = input("Enter a word: ")
string2 = ""
index = 0 

while index < len(string):
    i = string[index]  
    string2 = i + string2
    index = index + 1  

print("Original word - ", string)
print("New word - ", string2)