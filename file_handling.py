# file = open("students.txt","w")

# file.write("Keerti")
# file.write("Manasa")
# file.write("Poorvika")
# file.close()

# file = open("students.txt","a")

# file.write("Keerti")
# file.write("Manasa")
# file.write("Poorvika")
# file.close() 

def file_write(): 
        
    file = open("students.txt","w")

    file.write("Keerti")
    file.write("Manasa")
    file.write("Poorvika")

    file.close() 

def file_append(): 
        
    file = open("students.txt","a")

    file.write("Keerti")
    file.write("Manasa")
    file.write("Poorvika")
    file.close() 
# file_write()   
# file_append() 

def file_read():
    
    file = open("students.txt","r")

    print(file.read())

    file.close()
file_read()    



