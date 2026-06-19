# for i in range(10,0,-1):
#     print(i)

# while 
# i = 20
# while i>10:
#     print(i-10)
#     i-=1


# # recursion    
# def count(n):
#     if n==0:
#         return
#     print(n)
#     count(n-1)
# count(10)
    
# def hello():
#     for i in range(5):
#         print(i)
#         if i == 2:
#             break        
# print('hello')

# def count(n):
#     if n==0:
#         return
#     print(n)
#     count(n-1)
# count(5)

def sum_n(n):
    if n<= 0:
        return 0
    return n +sum_n(n-1)
print(sum_n)