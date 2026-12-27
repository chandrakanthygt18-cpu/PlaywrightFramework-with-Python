# #Example 1
# print('This is starting point of program ........')
# print('This is starting point of program ........')
# print('This is starting point of program ........')
#
# try:
#     print(x)
# except:
#     print('Exception occured')
#
# print('This is end of the program ........')
# print('This is end of the program ........')
# print('This is end of the program ........')
#
# # Example 2
# print('This is starting point of program ........')
# print('program in progress')
# try:
#     print(10/0)
# except ZeroDivisionError:
#     print('Exception occured and handled')
# print('Program in completed')
#
#
# try:
#     num1,num2=10,0
#     result=num1/num2
#     print('Result ',result)
# except ZeroDivisionError:
#     print('Thrown ZeroDivisionError exception')
#
# except SystemError:
#     print('Throen Syntax error exception')
# except:
#     print('Exception Exception')
#
# else:
#     print('No exception occured......')
# finally:
#     print('always executed ')

def enterage(num):
    if num<0:
        raise ValueError('Only Integers allowed')
    if num %2==0:
        print("Even")
    else:
        print("Odd")
enterage(5)
