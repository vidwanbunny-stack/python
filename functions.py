# # def vidwan(a,b):
# #     print(a+b)
# # vidwan(10,2)



# def reddy(name):
#     return name*30
# d=reddy(30) 
# print(d)

# def my_fun(*mylist):
#     for i in mylist:
#         print(i)
#     return 
# my_fun(1,2,3,4,5,6,)
# my_fun(2,3,4,5,67,4)

#nested loop
# def outerfunction(a,c,d):
#     return a*d/c
# def innerfunction(b):
#     return b
# d=outerfunction(2,3,5)  
# f=innerfunction(3)
# print(d)
# print(f)


# def outerloop():
#     print("this is outer loop")
#     def innerloop():
#         print("this is inner loop")
#     innerloop()
# outerloop() 


# lambda function
# f=lambda a,b,c:a+b+c
# print(f(20,30,40)) 
    
# a=[1,2,3,4,5,6,7,8]
# b=[]
# for i in a:
#     t=lambda a:a+1
#     b.append(t(i))
# print(b)


#advance function filter()
# x=[1,2,3,4,5,6]
# def nine(x):
#     if x>2:
#         return True
#     else:
#         return False
# f=filter(nine,x)
# print(list(f))  

#map()
# x=[1,3,4,5,6]
# s=[]
# def sunny(x):
#       return x+x
# y=map(sunny,x)
# s.append(list(y))
# print(s)

# from functools import reduce
# d=reduce(lambda a,b:a+b,[20,30,40,60,70,80])
# print(d)

# def reddy(a,b,c):
#     yield a*b*c
#     yield a+b+c
#     yield a-b-c
# x=reddy(5653,9643,9876) 
# print(x.__next__()) 
# print(x.__next__())
# print(x.__next__())  



# x=[1,2,3,5,6,7]
# def sunny(x):
#     return x+x
# f=map(sunny,x)
# print(list(f))
    


# password="vidwan"
# options='''
# 1.debit
# '''
# passwords=input("enter the password")
# if password==passwords:
#     print(options)
# option=int(input("enter the option"))

# def vidwan(a,b):
#     return 'remananing balance',b-a


# a=int(input("emter the debited amount"))
# b=1000

# print(vidwan(a,b))

    
# def my_fun(*mylist):
#     for i in mylist:
#         print(i)
#     return 
# my_fun(1,2,3,4,5,6,)
# my_fun(2,3,4,5,67,4)
  

    











    
       


    


