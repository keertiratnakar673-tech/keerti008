#  request={
#     "nmae":"xyz"
#     "password":"12345"
# }
# response={
#     "status":"success"
#     "token":"abc"
# }
# def authentication(request):
#     if(request["name"]=="xyz" and request["password"]=="12345")
#     return response 
#     else:
#         response["status"]="failed"
#         response["token"]="None"
#         return response
#         result=authentication(request)
#         print("Not successfull")
# print("Hello World")

# name = "Keerti R Ratnakar"
# num= 20 
# print( "Hello I am  "+ name + ", I am " + str(num) + " years old.") 

# price=200
# quantity=4
# product_name="Bag"
# def calculate():
#     if(price==200 and quantity==4):
#         total_price = price*quantity
#         print(total_price)
#         return total_price   

# calculate()

# x=int(input("Enter the value of x:"))
# y=int(input("Enter the value of y:"))
# print("sum = "+str(x+y) )
# print("sub = "+str(x-y))
# print("multiplication = "+str(x*y))
# print("division = "+str(x//y))
# print("modulus = "+str(x%y))

# x=int(input("Enter you age:"))
# if x>18:
#     print("Eligible")

# else:
#     print("Not Eligible")

# username=(input("Enter Username: "))
# password=int(input("Enter Password: "))

# if password==123 and username=="XYZ":
#     print("Login Successfull")

    
# elif password!=123 and username=="XYZ":
#     print("Login Not Successfull")
#     print("Entered Password is incorrect") 

# elif password==123 and username!="XYZ":

#     print("Login Not Successfull")
#     print("Entered username is incorrect ")
    
# else :
#     print("Login Not Successfull")
#     print("Both username and passwords are incorrect") 

# list = [1,6,5,9,0,1,6]
# print(type(list))
# print(list[1:6])
# list.append(4)
# print(list)
# list.sort() 
# print(list)
# list.sort(reverse=True)  #print(list)
# list.reverse() #print(list) 

#list.insert(3,2) #list.insert(idx,el)
#print(list)  # print(list.insert(3,2))
# list.remove(1) #removes first occurence of element [6,5,9,0,1,6]
# #print(list.remove(1)) print(list)
# list.pop(2) #list.pop(idx)    #print(list.pop(idx)) #print(list)

# tup = (1,6,5,9,0,1,6)
# print(tup[2])
# print(tup[1:3])

# empty_tup = ()
# print(empty_tup)

# tup1 = (1,)
# print(tup1)
# print(type(tup1))

# tup2 = (1)
# print(type(tup2))

# tup3 = ("hello")
# print(type(tup3))




# info = {
#     "name" : "XYZ",
#     "roll number" : 90,
#     "subjects&marks" : {
#         "phy":67,
#         "chem" : 89,
#         "C_Programming" : 99
#     }

# }
# print(type(info))
# info["subjects&marks"]["Java"] = 95
# print(info["subjects&marks"]["Java"])
# print(info)
# print(info["subjects&marks"]["chem"])

# set1 = {"hello", "world", 2, 3.14, (6,7,8)}
# set2 = set()
# set1.add("abc")
# set1.remove("hello")
# print(set1)
# set3 = {1,2,"hi"}
# set3.clear()
# set3.pop()

# print(set3)
# print(set1.union(set3))
# # print(set1.intersection(set3)) 
# multiple=int(input("Enter the table you want to learn(x):"))
# for i  in range(1,11)  :
#     print(str(multiple) + "x"+ str(i) + "=" + str(i*multiple))


# 5x1=5
# 5x2=10
# 5x3=15
# 5x4=20
# 5x5=25
# 5x6=30
# 5x7=35
# 5x8=40
# 5x9=45
# 5x10=50    

# classmates = ["Manasa","Umadevi","Sanjeev","Kavyashree","Poorvika"]
# roll_number=0
# for name in classmates : 
#     roll_number=roll_number+1
#     print( roll_number , name)

# def greet(name):
#     print("Hello",name)

# greet("Keerti Ratnakar")
# greet("Aishwarya")

# def add(a,b):
#     print(a+b)
# add(2,3)    
# add(5,6)

# def multiply(a,b):
#     return a*b 

# x=multiply(2,3)
# print(x)
# print(multiply(5,10)) 

# while True:
#     x=int(input("Enter x : "))
#     y=int(input("Enter y : "))
#     operator=(input("Enter for operator (or) enter a number to exit : "))
#     if operator=="*":
#         print(str(x*y))
#     elif operator=="+":
#         print(str(x+y))
#     elif operator=="-":
#         print(str(x-y))
#     elif operator=="//" :
#         print(str(x/y))
#     elif y==0 and operator=="/" :
#         print("Invalid input for y")   
#     else:
# #         break    
# balance=5000
# balance1=0
# balance2=0

# while True:

#     print("=======ATM Machine=======")
#     print("Enter your choice from 0 to 5 : ")
#     print("1.Check Balance")
#     print("2.Deposit Money")
#     print("3.Withdraw Money")
#     print("4.Transaction History")
#     print("5.Exit")
#     choice=int(input("Enter your choice : "))

#     if choice==1:
#      print("Current balance : ",balance) 
#     elif choice==2:
#             x=int(input("Enter the amount you want to deposit :   "))
#             if x>0:
#                 balance=balance+x
#                 balance1=balance1+x
#                 print("Deposit successful!")
#     elif choice==3:
#             y=int(input("Enter the amount you want to withdraw : "))
#             if y<=balance and y>0:
#                 balance=balance-y
#                 balance2=balance2+y
#                 print("Withdrawl successful!")   
#     elif choice==4:
#             print("=======TRANSACTION SUCCESSSFUL=======")
#             print("Deposited:",balance1)
#             print("Withdrawn:",balance2)    
#     elif choice==5:
#         print("Thank you for visiting")
#         break        




    





    
   
          
    



















    












