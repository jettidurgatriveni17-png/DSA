# stack = []
# stack.append(5)
# stack.append(6)
# print(stack)
# stack.pop()
# print(stack)
# stack.append(7)
# stack.append(4)
# print(stack,stack)
# print(stack[-1])
# print(len(stack)==0)
# stack = [5,7,6,4,3]
# t = 7
# for i in stack:
#     if stack.pop() == t:
#         print('found')


# stack = [5,3,8,2,9]
# l = len(stack)
# t = 8
# for i in stack:
#     if stack.pop() == t:
#         print("found")
#         break

stack = [5,3,8,2,9]
for i in stack:
    print(i,stack.pop())