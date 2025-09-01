# # l1 = [3, 6, 9, 12, 15, 18, 21]
# # l2 = [4, 8, 12, 16, 20, 24, 28]
# # l3 = []
# # l4 = []
# # for i in l1:
# #     if l1.index(i)%2 == 0:
# #         l3.append(i)
# #     else:
# #         l4.append(i)
# #
# # print(type(l3))
# from os import remove
#
# # sample_list = [34, 54, 67, 89, 11, 43, 94]
# # a = sample_list[4]
# # sample_list.remove(sample_list[4])
# # sample_list.insert(2,a)
# # sample_list.append(a)
# # print(sample_list)
#
# # sample_list = [11, 45, 8, 23, 14, 12, 78, 45, 89]
# # a = int((len(sample_list))/3)
# # print(a)
# #
# # list1, list2, list3 = sample_list[0:a], sample_list[a:len(sample_list)-a], sample_list[len(sample_list)-a:]
# # print(list1,list2,list3)
# # x = list1[::-1]
# # y = list2.reverse()
# # z = list3.reverse()
# # print(x,y,z)
#
# # sample_list = [11, 45, 8, 11, 23, 45, 23, 45, 89]
# # my_dict = {}
# # for i in sample_list:
# #     my_dict[i] = sample_list.count(i)
# # print(my_dict)
#
# # first_list = [2, 3, 4, 5, 6, 7, 8]
# # second_list = [4, 9, 16, 25, 36, 49, 64]
# # l1 = zip(first_list,second_list)
# # print(set(l1))
# # first_set = {23, 42, 65, 57, 78, 83, 29}
# # second_set = {57, 83, 29, 67, 73, 43, 48}
# # common = first_set & second_set
# # print(common)
# # print(first_set - common)
#
# # first_set = {27, 43, 34}
# # second_set = {34, 93, 22, 27, 43, 53, 48}
# # print(first_set.issubset(second_set))
# # print(second_set.issubset(first_set))
# # print(first_set.issuperset(second_set))
# # print(second_set.issuperset(first_set))
# # first_set.clear()
# # print(first_set)
# roll_number = [47, 64, 69, 37, 76, 83, 95, 97]
# sample_dict = {'Jhon':47, 'Emma':69, 'Kelly':76, 'Jason':97}
# list1 = []
# dict_values = list(sample_dict.values())
# print(dict_values)
# for i in roll_number:
#     if i in dict_values:
#         list1.append(i)
#
# print(list1)
# # speed = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52, 'June': 53, 'july': 54, 'Aug': 44, 'Sept': 54}
# # speed_list = list(speed.values())
# # print(speed_list)
# # print(list((set(speed_list))))
# # sample_list = [87, 45, 41, 65, 94, 41, 99, 94]
# # l1 = tuple(set(sample_list))
# # print(max(l1))
# # print(min(l1))
# # list1 = [100, 200, 300, 400, 500]
# # print(list1[::-1])
#
# # numbers = [1, 2, 3, 4, 5, 6, 7]
# # num_list = []
# # for i in numbers:
# #     num_list.append(pow(i,2))
# # print(num_list)
#
# # sports = ['Cricket', 'Football', 'Hockey', 'Football', 'Tennis']
# # count = 0
# # for i in sports:
# #     if i == "Football":
# #         count = count + 1
# # print(count)
# # numbers = [5, 2, 8, 1, 9]
# # print(sorted(numbers,reverse=True))
# # l1 = [10, 20, 30]
# # print(l1.copy())
# # list_a = [1, 2]
# # list_b = [3, 4]
# # list_a.extend(list_b)
# # print(list_a)
# #
# # list1 = ["Mike", "", "Emma", "Kelly", None, "Brad"]
# # list2 = []
# # for i in list1:
# #     if i:
# #         list2.append(i)
# # print(list2)
#
# # list1 = [5, 20, 15, 20, 25, 50, 20]
# # for i in list1:
# #     if i == 20:
# #         list1.remove(i)
# #
# # print(list1)
# # my_list = [1, 2, 3, 'Jessa', 4, 5, 'Kelly', 'Jhon', 6]
# # new_list = []
# # for i in my_list:
# #     if isinstance(i,int):
# #         new_list.append(i)
# # print(new_list)
#
# # nes_list = [[1, 2], [3, 4], [5, 6, 7]]
# # final_list = []
# # for i in nes_list:
# #     if isinstance(i,list):
# #         for j in i:
# #             if isinstance(j,int):
# #                 final_list.append(j)
# # print(final_list)
# # print(final_list.index(55))
# # print(final_list[4])
# # print(nes_list[1][1])
#
# # list1 = ["M", "na", "i", "Ke"]
# # list2 = ["y", "me", "s", "lly"]
# # list3 = []
# # for i in range(len(list1)):
# #     list3.append(list1[i] + list2[i])
# # print(list3)
#
# # list1 = ["Hello ", "take "]
# # list2 = ["Dear", "Sir"]
# # list3 = []
# # for i in list1:
# #     for j in list2:
# #         list3.append(i+j)
# # print(list3)
# # list1 = [10, 20, 30, 40]
# # list2 = [100, 200, 300, 400]
# # list3 = list2[::-1]
# # for i in range(len(list1)):
# #     print(list1[i], list3[i])
# # list1 = [5, 10, 15, 20, 25, 50, 20]
# # a = []
# # for i in range(len(list1)):
# #     if list1[i] == 20:
# #         a.append(i)
# # print(a)
# # dict1 = {'x': 10, 'y': 20, 'z': 10}
# # dict2 = {'x': 10, 'y': 20, 'z': 10}
# # length_list = len(list(dict1.values()))
# # length_set = len(set(list(dict1.values())))
# # if length_set == length_list:
# #     print("False")
# # else:
# #     print("True")
#
#
#
#
# # in_str = "hello world from python i love programming"
# # out_str = "Hello-World-From-Python-i-Love-Programming"
#
# # complete_list = [('Apple',1), ('Banana',3),('Orange',7),('Guava',8),('Apple',9), ('Banana',4)]
# # my_dict = {}
# # #output = {'Apple':[1,9], 'Banana':[3,4], 'Orange':7, 'Guava':8}
# # for item in complete_list:
# # in_str = "hello world from python i love programming"
# # str1 = ""
# # # str1 = in_str.replace(" ","-")
# # list1 = in_str.split()
# # print(list1)
# # for i in list1:
# #     i = i.replace(i[0],i[0].upper())
#
# # print(str1)
# # dict1={}
# # complete_list = [('Apple',1), ('Banana',3),('Orange',7),('Guava',8),('Apple',9), ('Banana',4)]
# # for i in complete_list:
# #     if i[0] in dict1.keys():
# #         dict1[i[0]].append(i[1])
# #     else:
# #         dict1[i[0]] = [i[1]]
# # print(dict1)
in_str = "hello world from python i love programming"
str1 = ""
list1 = in_str.split(" ")
for i in list1:
    i = i.replace(i[-1],i[-1].upper())
    print(i)

#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
