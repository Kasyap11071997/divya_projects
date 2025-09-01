# import string
#
# from Tools.scripts.make_ctype import values

# random_list = [1,2,[1,2,3],(1,3),'e','epam',{1:4, 2:5, 3:6}]
# flat_list = []
#
# for item in random_list:
#         if isinstance(item, int):
#             flat_list.append(item)
#         elif isinstance(item, list) or isinstance(item, tuple):
#             for element in item:
#                 if isinstance(element, int):
#                     flat_list.append(element)
#         elif isinstance(item, dict):
#             for key, value in item.items():
#                 if isinstance(key, int):
#                     flat_list.append(key)
#                 if isinstance(value, int):
#                     flat_list.append(value)
#
# print(flat_list)
# print(sum(flat_list))


# sent = "The fox jumps over the lazy dog"
# original_list = sent.split()
# print(original_list)
# word_count = []
# for i in original_list:
#     word_count.append(len(i))
# print(word_count)
# print(max(word_count))
# print(original_list[word_count.index(max(word_count))])


# name = 'aadsffbvvcxddfg'
# for i in name:
#     if name.count(i) == 1:
#         print(i)
#         break


# word = "ManvikViraj"
# count = 0
# for i in word:
#     if i.isupper():
#         count = count + 1
# print(count)

# flat_list = []
# nes_list = [1, [2, [3, 4], 5], 6]
# for item in nes_list:
#     if isinstance(item,int):
#         flat_list.append(item)
#     elif isinstance(item,list):
#         for element in item:
#             if isinstance(element,int):
#                 flat_list.append(element)
#             elif isinstance(element,list):
#                 for i in element:
#                     if isinstance(i,int):
#                         flat_list.append(i)
# print(flat_list)

# class Calculator:
#
#     def addition(self,a,b):
#         res = a+b
#         return res
#
#     def subtraction(self,a,b):
#         res1 = a-b
#         return res1
#
#     def multiplication(self,a,b):
#         res2 = a*b
#         return res2
#
#     def division(self,a,b):
#         res3 = a/b
#         return res3
#
# op = Calculator()
# print(op.addition(12,6))
# print(op.subtraction(5,3))
# print(op.multiplication(14,7))
# print(op.division(9,3))


# class Rectangle:
#     def __init__(self,width,height):
#         self.width = width
#         self.height = height
#
#     def Area(self):
#         res = self.width * self.height
#         return res
#
# rect = Rectangle(5,10)
# print(rect.Area())

# class Calculator:
#
#
#     def addition(self,a,b):
#         try:
#
#             c = a+b
#             return c
#         except Exception as e:
#             print(str(e))
#     def subtraction(self,a,b):
#         c = a-b
#         return c
#
# op = Calculator()
# print(op.addition(4,'x'))
#print(op.subtraction(6,5))



# ItemsInCart = 0
# def add_to_cart(Items_to_add):
#     if Items_to_add < 0:
#         raise Exception("Items to cart cannot be zero")
#     # elif 1< Items_to_add < 5:
#     #     print("Items in cart =")
#     elif Items_to_add > 5:
#         raise Exception("Cart limit exceeded")
#
# try:
#     add_to_cart(-1)
#     add_to_cart(6)
# except Exception as e:
#     print(e)

# ItemsInCart = 0
#
#
# def add_to_cart(items_to_add):
#     global ItemsInCart
#     if items_to_add < 0:
#         raise Exception("Cannot add a negative number of items.")
#     elif (ItemsInCart + items_to_add) > 5:
#         raise Exception("Cart limit exceeded.")
#     else:
#         ItemsInCart = ItemsInCart + items_to_add
#         print(f"{items_to_add} items added. Total in cart: {ItemsInCart}")
#
#
# try:
#     add_to_cart(2)
#     add_to_cart(6)
#     add_to_cart(-1)
# except Exception as e:
#     print(e)


# str = "India"
# print(str[-1])
# print(str[:-1])
# print(str[::-1])

# list1 = ['my','name']
# list2 = ['is','john']
# print(list1 + list2)
# list1.extend(list2)
# print(" ".join(list1))

# list1 = ['a','b','c','d']
# list2 = [1,2,3]
# x = zip(list1,list2)
# print(dict(x))

# str = input("Enter a string: ")
# up_str = str.lower()
# up_str1 = up_str.replace(" ","_")
# no_chars = string.punctuation
# remove_chars = str.maketrans("","",no_chars)
# up_str2 = str.translate(remove_chars)
dict1 = {}
list1 = []
my_dict = {'employee_name': ['Kasyap', 'Divya', 'Deepika'], 'emp_id': [1, 420, 840], 'salary': [10, 20, 30], 'dept': ['Development', 'Testing', 'Support']}
#print(list(zip(*my_dict.values())))
for i,j in enumerate(zip(*my_dict.values())):
    dict1["employee_name"] = j[0]
    dict1["emp_id"] = j[1]
    dict1["salary"] = j[2]
    dict1["dept"] = j[3]
    list1.append(dict1)
print(list1)