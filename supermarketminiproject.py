# from datetime import datetime

# username=input("enter the name ")


# lists=''' 
# rice 30rs
# dal   20rs
# colgate 40rs
# mirchi  90rs
# bajji   60rs'''

# price=0
# total_price=0
# finalprice=[]
# qlist=[]
# pricelist=[]
# ilist=[  ]
# plist=[]

# items={"rice":40,"dal":20,"colgate":40,"mirchi":90,"bajji":60}
# option=int(input(" if you want know the items press 1"))
# if option==1:
#     print(lists)
# for i in range (len(items)) :
#     inp1=int(input("enter the one for buy items or 2"))
#     if inp1==2:
#        break
#     if inp1==1:
#         item=input("enter the item")
#         quantity=int(input("enter the quantity"))
#         if item in items.keys():
#          price=quantity*(items[item])
#          pricelist.append((item,price,quantity,items))
#          total_price+=price
#          plist.append(price)
#          qlist.append(quantity)
#          ilist.append(item)
#          gst=(total_price*5)/100
#          finalprice=gst+total_price
#         else:
#           print("enterd item is not there")   
#     else:
#      print("enterd wrong number ")   
#     inp=input("if you want the bill press yes or N0")  

#     if inp=="yes":
#       pass
#       if finalprice!=0:
#        print(25*"=","reddy supermarket",25*"=")
#        print(28*"","jangaon")
#        print("NAME",username,50*"","Date",datetime.now())
#        print(75*"-")
#        print("sno",8*" ",'items',8*" ",'Quantity',3*" ",'price')
#        for i in range (len(pricelist)):
#         print(i,20*'',20*'',qlist[i],3*'',ilist[i],plist[i])
#         print(75*"-")
#         print(50*"=","total price:",total_price)
#         print(50*"=","total price:",total_price)
#         print('gst amount:',50*"",gst)
#         print(75*"=")
#         print(50*"","total amount:",finalprice)

# super market project
from datetime import datetime

username=input("enter the name")

lists='''
rice 40/kg
dal  20/kg
mirchi 40/kg'''
price=0
pricelist=[]
totalprice=0
qlist=[]
plist=[]
ilist=[]
finallist=[]

items={}
items={'rice':40,"dal":20,"colgate":40,"mirchi":90,"bajji":60}
option=int(input(" if you want know the items press 1:"))
if option==1:
  print(lists)
  for i in (items):
    inp1=int(input("enter 1 if you want to buy items or 2 to exit:"))
    if inp1==2:
        break
    if inp1==1:
       item=input("enter the item")
       quantity=int(input("enter the number of quantity"))
       if item in items.keys():
          price=quantity*(items[item])
          pricelist.append((items,price,item,quantity))
          totalprice+=price
          qlist.append(quantity)
          plist.append(price)
          ilist.append(item)
          gst=(totalprice*5)/100
          finalprice=gst+totalprice
       else:
          print("enterd the wrong item")        
    else:
       print("you have enterd wrong number")
    inp=input("enter yes if you want bill")
    if inp=="yes":
     pass
    if finalprice!=0:
      print(25*"=","reddy market",25*"=")
      print(28*"-","jangaon",28*"-")
      print("NAME:",username,8*"",datetime.now())
      print(75*"-")
      print("sno",8*"","list",8*"","quantity",3*"","price")
      for i in range (len(pricelist)):
       print(i,8*"",15*"",ilist,qlist,8*"",plist)
       print(75*"-")
       print(50*"=","Total amount",totalprice)
       print("gst",50*"",gst)
       print(75*"-")
       print(50*"","final amount",finalprice)

          
       

          














    





