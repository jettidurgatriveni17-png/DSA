# num = 3
# if num % 2 == 0:
#     if num>1:
#         print('even positive')
#     else:
#         print('even negative')
# else:
#     if num>0:
#         print('odd positive')
#     else:
#         print('odd negative')

num = 2
if num%2==0 and num>1:
    print('even positive')
    if 100%num==0:
        print('super number')
elif num%2==0 and num<0:
    print('even negative')
elif num%2==1 and num>1:
    print('odd positive')
elif num%2==1 and num<0:
    print('odd negative')
