str1 = "ababcabcabcabdc"
dict1 = {}
for i in range(len(str1)):
    for j in range(i+1,len(str1)):
        dict1[str1[i:j]] = str1.count(str1[i:j])

print(dict1)
print(max(dict1,key = dict1.get))
