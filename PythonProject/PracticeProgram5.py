#from curses.ascii import islower
# import string
# from os import remove
#
# from Tools.demo.spreadsheet import translate
# from numpy.ma.extras import average
# from pandas.conftest import ordered
#
# from PracticeProgram3 import my_dict

# print(str1[0])
# print(str1[-1])
# a = int((len(str1))/2)
# print(a)
# print(str1[0] + str1[-1] + str1[a])

# a = int(len(str1)/2)
# print(str1[a])
# print(str1[a+1])
# print(str1[a-1])

# middle = int(len(str1)/2)
# print(str1[middle])
# x = str1[0:middle]
# y = str1[middle:]
# res = x + str2 + y
# print(res)
# str1 = "kasyap"
# str2 = "divya"
# str3 = ""
# x = int(len(str1)/2)
# y = int(len(str2)/2)
# res = str1[0] + str2[0] + str1[x] + str1[y] + str1[-1] + str2[-1]
# print(res)
# for i in range(len(str1)):
#     try:
#
#         str3 = str3 + str1[i] + str2[i]
#     except IndexError:
#         str3 = str3 + str1[i]
#
# print(str3)
# str1 = "PyNaTive"
# str2 = ""
# str3 = ""
# for i in str1:
#     if i.islower():
#         str2 = str2 + i
#     elif i.isupper():
#         str3 = str3 + i
# print(str2 + str3)

# str1 = "P@#yn26at^&i5ve"
#
# count_digit = 0
# count_alphabet = 0
# count_special = 0
# for i in str1:
#     if i.isdigit():
#         count_digit = count_digit + 1
#     elif i.isalpha():
#         count_alphabet = count_alphabet + 1
#     else:
#         count_special = count_special + 1
# print(count_digit)
# print(count_special)
# print(count_alphabet)
# str1 = "Manvik"
# str2 = "Viraj"
# str3 = str2[::-1]
# str4 = ""
# for i in range(len(str1)):
#     try:
#
#         str4 = str4 + str1[i] + str3[i]
#     except IndexError:
#         str4 = str4 + str1[i]
# print(str4)

# s1 = "yn"
# s2 = "PYnative"
# s3 = 0
# for i in s1.lower():
#     if i in s2.lower():
#         s3+=1
# if s3 == len(s1):
#     print("True")
# else:
#     print("False")

# str1 = "Welcome to USA. usa awesome, isn't it?"
# str2 = "UsA"
# count = 0
# str1_list = str1.lower().split()
# print(str1_list)
# for i in str1_list:
#     if str2.lower() in i:
#         count = count + 1
# print(count)
# str1 = "PYnative29@#8496"
# s = []
# for i in str1:
#     if i.isdigit():
#         s.append(int(i))
# print(sum(s))
# print(average(s))

# str1 = "apple"
# my_dict = {}
# for i in str1:
#     my_dict[i] = str1.count(i)
# print(my_dict)

# str1 = "Emma is a data scientist who knows Python. Emma works at google."
# s= str1.find("Emma")
# print(s)
# str1 = "Emma-is-a-data-scientist"
# s = str1.replace("-", " ")
# print(s)

# str1 = "/*Jon is @developer & musician"
# remove_chars = string.punctuation
# miss_chars = str1.maketrans("","",remove_chars)
# print(miss_chars)
# res = str1.translate(miss_chars)
# print(res)

# str1 = 'I am 25 years and 10 months old'
# s= ""
# for i in str1:
#     if i.isdigit():
#         s = s + i
# print(s)
# str1 = "Emma25 is Data scientist50 and AI Expert"
# str1_list = str1.split()
# list_1 = []


# for word in str1_list:
#     is_digit = False
#     is_alpha = False
#     for i in word:
#         if i.isalpha():
#             is_alpha = True
#         if i.isdigit():
#             is_digit = True
#     if is_alpha and is_digit:
#         list_1.append(word)
# print(list_1)



# str1 = '/*Jon is @developer & musician!!'
# chars = string.punctuation
# a = len(chars)
# res = str1.maketrans(chars,"#"*a)
# print(str1.translate(res))

# str1 = "manvikviraj"
# for i in str1:
#     if str1.count(i) > 1:
#         str1 = str1.replace(i,"")
# print(str1)

#my_dict = {'name': 'Alice', 'age': 35, 'city': 'New York'}
# my_dict["profession"] = "Doctor"
# my_dict['age'] = 40
# print(my_dict)
# print(my_dict['city'])
# del my_dict['city']
# print(my_dict)
# for key,value in my_dict.items():
#     if key == "age":
#         print(f"age is {value}")
#     #print(f"{key} : {value}")
# keys = ['Ten', 'Twenty', 'Thirty']
# values = [10, 20, 30]
# my_dict = dict(zip(keys,values))
# print(my_dict)
# my_dict = {'name': 'Alice', 'age': 35, 'city': 'New York'}
# my_dict.clear()
#
# print(my_dict)
#
# dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30}
# dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
# dict1.update(dict2)
# print(dict1)
# string1 = 'Jessa'
# dict1 = {}
# for i in string1:
#     dict1[i] = string1.count(i)
# print(dict1)
# data = {'person': {'name': 'Alice', 'age': 30}}
# new_dict = data['person']['age']
# print(f"Alice age is {new_dict}")
# sampleDict = {"class": {"student": {"name": "Mike","marks": {"physics": 70,"history": 80}}}}
# # new = sampleDict['class']['student']['marks']['history']
# # print(new)
# sampleDict['class']['student']['name'] = "jessica"
# print(sampleDict)
# employees = ['Kelly', 'Emma']
# defaults = {"designation": 'Developer', "salary": 8000}
# res = dict.fromkeys(employees,defaults)
# print(res)
#sample_dict = {"name": "Kelly","age": 25, "salary": 8000,"city": "New york"}
# res = {}
# res['name'] = sample_dict['name']
# res['salary'] = sample_dict['salary']
# print(res)
# del sample_dict['name']
# del sample_dict['salary']
# print(sample_dict)
# sample_dict = {'a': 100, 'b': 200, 'c': 300}
# s = list(sample_dict.values())
# print(s)
# for i in s:
#     if i == 200:
#         print("True")
# sample_dict = {"name": "Kelly","age":25,"salary": 8000,"city": "New york"}
# sample_dict['location'] = sample_dict.pop('city')
# print(sample_dict)
# sample_dict = {'Physics': 82,'Math': 65,'history': 75}
# print(min(sample_dict, key = sample_dict.get))
# print(min(sample_dict))
# print(min(sample_dict.values()))
# sample_dict = {
#     'emp1': {'name': 'Jhon', 'salary': 7500},
#     'emp2': {'name': 'Emma', 'salary': 8000},
#     'emp3': {'name': 'Brad', 'salary': 500}
# }
# sample_dict['emp3']['salary'] = 8500
# print(sample_dict)
# original_dict1 = {'a': 1, 'b': 2, 'c': 3}
# l1 = list(original_dict1.values())
# l2 = list(original_dict1.keys())
# print(l1,l2)
# print(dict(zip(l1,l2)))
# from collections import OrderedDict
# dict1 = {'apple': 3, 'zebra': 1, 'banana': 2, 'cat': 4}
# dict2 = OrderedDict(dict1)
# print(dict2)
# list1 = [1,2,3,4,5]
# list2 = []
# for i in list1:
#     list2.append(i+5)
# print(list2)
str1 = "ababcabcabcabdc"
dict1 = {}
for i in range(len(str1)):
    for j in range(i+1,len(str1)):
        dict1[str1[i:j]] = str1.count(str1[i:j])
print(dict1)
print(max(dict1,key = dict1.get))









