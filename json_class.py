import json
# data = [{"username" : "Keerti","password" : "1234"},{"username" : "XYZ","password":"6789"}]
# print(data[1]["username"]) 

# dictionary = {1:{"username":"Keerti",},2:{"password":"abcd"}}
# print(dictionary[1]["username"]) 
# dictionary[2]["password"]="xyz123"
# print(dictionary[2]["password"]) 


# response=[{"username":"Keerti","password":"123","emailId":"keerti@6284"},
# {"username":"XYZ","password":"456","emailId":"keerti@456"},
# {"username":"ABC","password":"789","emailId":"keerti@780"},] 

# file=open("data.json","w")
# json.dump(response,file,indent=2) 

# username=input("Enter username: ")
# password=input("Enter password:")
# request = {"username":username,"password":password} 
# response = {"status":"","message":"","token":""}
# def login(request):
#     if request["username"]=="Keerti" and request["password"]=="keerti123":
#         response["status"]="successfull" 
#         response["message"]="Login successfull"
#         response["token"]="bhjvghchbl"
#         return response
        
        
#     else:
#         response["status"]="unsuccessfull" 
#         response["message"]="Login unsuccessfull"
#         response["token"]="bhjvghchbl"  
        
#     return response
# print(login(request))


        

# print(request["username"]=="Keerti")


# print("----MENU----")
# print("1.Sign in")
# print("2.Sign up")
# print("3.Exit")
# request = {"username":username,"password":password} 
# response = {"status":"","message":"","token":""}
# choice=input("Enter your choice: ")


# def sign_in(request):
#      if choice==1 and request["username"]=="Keerti R Ratnakar" and request["password"]=="Keerti**34":
#             username=input("Enter username: ")
#             password=input("Enter password: ") 
#             response["status"]="Successfull"
#             response["message"]="Sign in Successfull"
#             response["token"]="bhjvtycfvijm"
#             return response
#             print(sign_in(request))
#             while True:
#                      x=int(input("Enter x : "))
#                      y=int(input("Enter y : "))
#                      operator=(input("Enter for operator (or) enter a number to exit : "))
#                      if operator=="*":
#                             print(str(x*y))
#                      elif operator=="+":
#                             print(str(x+y))
#                      elif operator=="-":
#                             print(str(x-y))
#                      elif operator=="//" :
#                             print(str(x/y))
#                      elif y==0 and operator=="/" :
#                             print("Invalid input for y")   
#                      else:
#                             break    
#                      else:   
#                             response["status"]="Not Successfull"
#                             response["message"]="Sign in NOT Successfull"
#                             return response
#                             print(sign_in(request))  
#      else: 
#           if choice==2
#                response["status"]=" Not Successfull"
#                response["message"]="Sign in NOT Successfull"
#                response["token"]="bhjvtvhgcvgv"
#                return response
    
# def sign_up(request):
#         if choice==2:
#                      print(sign_up(request)) 
#                      username=input("Enter username: ")
#                      password=input("Enter password: ") 
#                      request=[{"username":"","password":""}]
#                      print(sign_up(request)) 
#                      file=open("website.json","w")
#                      json.dump(request,file,indent=2)
#                      print(sign_up(request)) 

# while True:         
       
#        elif choice==2:
#               print(sign_up(request))
#        elif choice==3:
#               print("Exit") 
#               break        

import json

FILE_NAME = "data.json"

def load_data():
    try:
        file = open(FILE_NAME,"r")
        data = json.load(file) 
        
        file.close()

        return data 
    except:
        return []

def save_data(users):

    file = open(FILE_NAME,"w")

    json.dump(users,file,indent=4)

    file.close()

def sign_up(): 

    users = load_data()

    username=input("Enter username : ")
    password=input("Enter password : ")

    for user in users:
            if user["username"] == username:
                print("User already exists")      
                return []

            
    new_users = {
            "username":username,
            "password":password
    }
    users.append(new_users)
    save_data(users)  


def sign_in():

    users = load_data()

    username=input("Enter username : ")
    password=input("Enter password : ") 

    for user in users:
        if user["username"] == username and user["password"] == password:
          print("User Exist and logged in") 
          return
    else:
     print("Invalid username or password")   
     return 

     

print("----MENU----")
print("1.Sign Up")
print("2.Sign In")
print("3.Exit")


choice=input("Enter your choice : ") 
while True:

    if choice=="1":
        sign_up()  
        load_data()
        break
    elif choice=="2":
        sign_in()
        load_data()
        break
    else:
        print("EXIT")
        break
       
     
   
                     
      


    


      

 








    

  







