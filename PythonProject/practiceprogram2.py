# from PracticeProgram1 import file1
# #
# #
# class file2:
#     def method2(self):
#         # file1.method1()
#         filel = file1()
#         filel.method1()
#         # p1.method1()
#         print("I am hardworking")
# mylist =[15,6,7,10,12,10,20,10]
# word = str(input("Enter a string : "))
#
# if (word.count("cat") == word.count("dog")):
#     print("True")
# else:
#     print("False")

# name = 'Python is 1'
# str_list = []
# space_list = []
# num_list = []
# for i in name:
#     if i.isdigit():
#         num_list.append(i)
#
#     elif i.isalpha():
#         str_list.append(i)
#
#     elif i.isspace():
#         space_list.append(i)
#
# print(len(num_list))
# print(len(str_list))
# print(len(space_list))

# seq = [100, 4, 200, 1, 3, 2]
# seq1 = sorted(seq)
# print(seq1)

# word = 'aeiouAghdfrEIOU'
# count = 0
# vowel_list = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
# for i in word:
#     if i in vowel_list:
#         count = count + 1
# print(count)

#sent = 'abcabcbb'










# p2 = file2()
# p2.method2()
# # p1.file()
#
# mylist =[15,6,7,10,12,10,20,10]
# count = 0
# for i in mylist:
#     if i == 10:
#         count = count + 1
# print(count)

# num = int(input("Enter a number: "))
# fact = 1
# for i in range(1,num+1):
#     fact = fact * i
#
# print(fact)

# num = int(input("Enter a number: "))
# summ = 0
# num_str = str(num)
# n = len(num_str)
# for digit in num_str:
#     summ = summ + pow(int(digit),3)
#
# if summ == num:
#     print("It is Armstrong number")
# else:
#     print("It is not a Armstrong number")
#
# print(summ)

# num = int(input("Enter a number: "))
# flag = False
# if (num == 0)|(num == 1):
#     print("It is not a prime number")
# elif num > 1:
#     for i in range(2,num):
#         if num % i == 0:
#             flag = True
#             break
# if flag:
#     print("It is not a prime number")
#
# else:
#     print("It is a prime number")
#

# name = 'manvikviraj'
# count = 0
# vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I','O','U']
# for i in name:
#     if i in vowels:
#         count = count + 1
# print(count)
nes_list = [1,2,4,[1,2,3],6,7]
flat_list = []
for item in nes_list:
    if isinstance(item,int):
        flat_list.append(item)
    elif isinstance(item,list):
        for i in item:
            if isinstance(i,int):
                flat_list.append(i)


print(flat_list)







