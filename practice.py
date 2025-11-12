#find the given number is positive are negative or zero
# while True:
#  a=int(input("enter the number"))
#  if a>0:
#     print("number is positive")
#  elif a==0:
#     print("number is zero")
#  elif a<0:
#     print("number is negative") 
#     break  

# #number is even are odd
# a=[20,15,16,30]
# for i in a:
#     if i%2==0:
#         print("the given number is even",i)
#     elif i%2!=0:
#         print("the remaning number is odd",i)

#number is leap year or not 
# def nimma(a):
#     return ((a %400==0 and  a %100!=0) or ( a %4==0))
# num=int(input("enter the number"))   
# if nimma(num):
#     print("it is the leap year")
# else:
#     print("it is not leap year") 

# a=int(input("enter the num"))
# if a %400==0 and  a %100!=0 or  a %4==0:
#     print("it is leap year")
# else:
#     print("it is not ")    

# a=[20,30,40,39]
# for i in a:
#     if i>39:
#         print("it is the maximum number",i)
#     elif i<39:
#      print("remaning are not maximum numbers:",i) 
#     else:
#         print("it is equal")

# maximum number among them 
# a=[20,30,40,19]
# if 20>=30 and 20>=40 and 20>=19:
#     print("largest is" ,20)
# elif 30>=20 and 30>=40 and 30>=19:
#     print("largest no is :",30)
# elif 40>=20 and 40>=30 and 40>=19:
#     print("largest no is ",40)
# else:
#     print(" largest is :",19)
          
# a=int(input(" enter the number"))
# b=int(input("enter the number"))
# c=int(input("enter the number"))  
# if a>b and a>c:
#     largest=a
# elif b>a and b>c:
#     largest=b
# else:
#     largest=c
# print('largest number is ',largest) 

# a='''
# 1.debit
# 2.credit'''
# print(a) 
# amount=1000
# option=int(input("enter the option"))
# def debit(debitamount):
#  if option==1:
#      return amount-debitamount
   
        
# def credit(creditamount):
#  if option==2:
#      return creditamount+amount
# a=int(input("enter the debit amount"))
# b=int(input("enter the amount credit"))   
# print(debit(a))
# print(credit(a))

# import threading


# def vidwan(num):
#     print("square numbers")
#     for i in num:
#         print("first function",i*10)
        
# def naidu(num):
#     print("cube numbers")
#     for i in num:
#         print(i*10*10)
        
        
# l=[1,2,3,4,5,6]


# t1=threading.Thread(target=vidwan,args=(l,))

# t2=threading.Thread(target=naidu,args=(l,))

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("vidwan reddy")

# #permutation program
# def get_permutaion(string,i=0):
#     if i==len(string):
#         print("".join(string))
#     for j in range(i,len(string)):
#         words=[k for k in string]
#         print(words[i])
#         print(words[j])
#         words[i],words[j]=words[j],words[i]
#         get_permutaion(words,i+1)
# get_permutaion('kite')        

# def getpermutation(string,i=0):
#     if i==3:
#         print("".join(string))
#     for k in range(i,len(string)):
#        word= [c for c in string] 
#        word[i],word[k]=word[k],word[i]
#        getpermutation(word,i+1)
# getpermutation('run')       

# def mymethod(i):
#     if i>1:
#         for k in range(2,i):
#             if i%k==0:
#                print("not a prime number")
#         print("primenumber")
#     print("not a prime")
# s=int(input("enter the number"))    
# print(mymethod(s))

# for i in range(1001):
#     num=i
#     result=0
#     n=len(str(i))
#     while(i!=0):
#      digit=i%10
#      result+=digit**n
#      i=i//10
#     if num==result:
#      print(result)

# for i in range(2000):
#     num=i
#     result=0
#     total=0
#     n=len(str(i))
#     while(i!=0):
#         digit=i%10
#         result+=digit**n
#         i=i//10
#     if num==result:
#         print(result)
# import math
# number=int(input('enter the number')) 
# result=math.factorial(number)
# print(result)   

# for i in range(6,2,2):
#     for k in range(i):
#         print("*","=")

name = input(" what is your name tony? ")
print(name)



  

    
    
    












        

    



    
















                   
    


    









         