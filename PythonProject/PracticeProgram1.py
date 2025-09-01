# # x = lambda a, b : a * b
# # print(x(2,3))
# from pandas.core.indexers import length_of_indexer
#
#
# # import pandas as pd
# #
# # df = pd.read_json('{"id":"ANyPxKoYwRnTese_O9j4snF6-kVOpP1Kj78ltuTEVOcUeoH4aPkxGywYPbIB9e4KnU9BbOGavzKO","type":4}')
# # print(df)
#
# # import requests
# # import pandas as pd
# #
# # response = requests.get("https://googleads.g.doubleclick.net/pagead/id")
# # print(response.content)
# # df = pd.read_json(response.content)
# # print(df)
# # class Dog:
# #     def __init__(self, breed,name):
# #         self.name = name
# #         self.breed = breed
# #
# #     def bark(self):
# #         print(f"{self.name}  barks")
# #
# # dg = Dog("pug","tommy")
# # print(dg.name)
# # print(dg.breed)
# # dg.bark()
#
# # class file1:
# #     @classmethod
# #     def method1(cls):
# #         print("I am a good girl")
#
#
# x = lambda y,z:y+z
# #
#
# print(x(4,5))
# # string = "Divya"
# # rev_string =""
# # for i in range(len(string)):
# #     rev_string = rev_string + string[len(string)-i-1]
# # # rev_string
# # print(rev_string)
#
#name = 'Python is 1'
#res = name.split('c')
#print(res)
#
#
# # sentence = "The fox jumps over the lazy dog"
# # word_count = []
# # res = sentence.split()
# # for word in res:
# #     word_count.append(len(word))
# # # print(word_count)
# # # print(max(word_count))
# # # print(word_count.index(max(word_count)))
# # print(res[word_count.index(max(word_count))])
#
#
# # name = "aadsffbvvcxddfg"
# # for i in name:
# #     if name.count(i)==1:
# #         print(i)
#        # break
# # count = 0
# # name = "KasYaP"
# # for i in name:
# #     if i.isupper():
# #         count = count + 1
# #         print(i)
# # print(count)
#
#
# #
# # def flatten(list2):
# #     flat_list = []
# #     for inner in list2:
# #         if isinstance(inner,list):
# #             flat_list.extend(flatten(inner))
# #         else:
# #             flat_list.append(inner)
# #     return flat_list
# #
# # list2 = [1,1,[1,2],[1,3],2]
# # print(flatten(list2))
# # list1 = [1,[],'123',[]]
# # for i in list1:
# #     if i == []:
# #         list1.remove(i)
# #
# # print(list1.remove())
#
# # class Calculator:
# #
# #
# #     def addition(self,a,b):
# #         try:
# #
# #             c = a+b
# #             return c
# #         except Exception as e:
# #             print(str(e))
# #     def subtraction(self,a,b):
# #         c = a-b
# #         return c
# #
# # op = Calculator()
# # print(op.addition(4,'x'))
# # print(op.subtraction(6,5))
#
# # num = int(input("Enter a number : "))
# # if int(num**0.5)**2 == num:
# #     print(f" {num} is perfect square")
#
# # temp_list = []
# # temp = [20,2,10,5]
# # for i in temp:
# #     temp_list.append(i+95.8)
# # print(temp_list)
#
# # name = "arjunviraj"
# # for i in name:
# #     if name.count(i) > 1:
# #         print(i)
#
# #
# # num = int(input("Enter a number : "))
# # flag = false
# # if (num == 0) || (num == 1):
# #     print("It is not a prime number")
# #
# # elif num > 1:
# #     for i in range(2,num):
# #         if(num % i) == 0:
# #             flag = true
# #             break
# #
# #             print("It is a prime number")
# #         else:
# #
# #
# #             print("it is not a prime number")
#
# # list = [1,4,6,2,1]
# # print(min(list))
# # print(max(list))
#
# # list = [1,3,4,5,6]
# # temp = 0
# # temp = list[0]
# #
# # list[0] = list[-1]
# # list[-1] = temp
# #
# # print(list)
#
# list = ['divya', 'is', 'good', 'divya']
# # for i in list:
# #     if list.count(i) > 1:
# #         del list[i]
# #
# #         print(list)
# res = set(list)
# print(res)
# # def proper(nes_list):
# #     res_list = []
# #     for i in nes_list:
# #         if isinstance(i,list):
# #             res_list.extend(proper(i))
# #         else:
# #             res_list.append(i)
# #     return res_list
# #
# # nes_list = [1,2,4,[1,2,3],6,7]
# # print(proper(nes_list))
#
#
# # #list = ["geeks", "for", "geeks"]
# # #for n in list:
# #  #   if n == 2:
# #   #      list.remove(n)
# # #print(list)
# #
# # #original_list = [1, 2, 3, 4, 5]
# # #index_to_remove = 2
# # #updated_list = [element for i, element in enumerate(original_list) if i != index_to_remove]
# #
# # #print(updated_list)
# # #list = ["geeks", "for", "geeks"]
# # #n = 2
# # #list.remove(n)
# # #print(list)
# # # Online Python compiler (interpreter) to run Python online.
# # # Write Python 3 code in this online editor and run it.
# # # print("Try programiz.pro")
# # class Student:
# #     def __init__(self, Id, name, gender, total, percentage):
# #         self.Id = Id
# #         self.name = name
# #         self.gender = gender
# #         self.total = total
# #         self.percentage = percentage
# #
# #     def perc_total(self):
# #         self.percentage = 113
# #
# #     def perc_int(self):
# #         self.
# #
# #
# # s = Student(1, 'Sam Kumar', 'Male', 422, 84.44)
# # # s.setData()
# # # s.showData()
# # print(s.Id)
# #
# #
s = "geeks" # string
rev = ''.join(reversed(s))
print(rev)