# list1=[]
# for i in range(1,10000):
#     list.append(l)
# target == 10000
# seen = False
# list2=list1(range(1,10000))
# for i in list2:
#     if i == target:
#         seen = True
#         break
# if seen:
#     print('found')
# else:
#     print('Not found')


list1 = []
for i in range(1, 10001): 
    list1.append(i)

target = 10000
seen = False

list2 = list1.copy() 

for i in list2:
    if i == target:
        seen = True
        break

if seen:
    print('found')
else:
    print('Not found')