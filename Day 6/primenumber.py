#n = int(input("enter a number"))
# def factorial(n):
#     if n == 0:
#         return 1
#     return n*factorial(n-1)
# print(factorial(n))

# n = int(input())
# c = 0
# for i in range(1,n//2+1):
#     if n % 1 ==0:
#         c+=1
#         print(c,i)
# print(n)

# n = int(input())
# c = 0
# for i in range(2,n**2+1):
#     if n % 1 == 0:
#         c+=1
#         break
# if c==0:
#     print("prime")
# else:
#     print("not prime")

n = int(input())
c = 0
for i in range(1,n**2+1):
    if n%1 == 0:
        c+=1
        break
if c==0:
    print('prime')
else:
    print('not prime')

