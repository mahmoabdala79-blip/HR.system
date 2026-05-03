#the function to show employees 
employees = []
#list for storey eny data 
def show_all():
    if  not employees :
        #the line for if not found data 
        print ("Not found employees ")
    else :
        #the loop for to print data in dictionary 
        for i in employees :
            print ("_"*30)
            print (f" ID :{i['Id']}")
            print(f"Name :{i['name']} ")
            print (f"Jop : {i['jop']}")
            print (f"salary: {i['salary']}")
            print(f"history:{i['history']}")
            print(f"location: {i['location']}")
            print ("_"*30)



    return 

#________________________________________________________
#add employee
def add_employees ():
    #while loop for ask user if find error 
    while True :
        #for try and except if user input string 
        try:
            number_employees = int(input ("How many employees do you want to add  :"))#this line for user choice number employees 
            if number_employees <= 0 :#the line for user enter nunber less zero or 0
                print ("Enter number !")
            else :
                #loop for storing the data 
                for i in range ( number_employees) :
                    print ("_"*30)
                    name= input (f"Enter name for employee number {i+1} : ")
                    Id = i + 1
                    jop = input ("Enter the jop :")
                    salary = int (input ("Enter the salary  : "))
                    history = input ("Enter add data : ")
                    location = input ("Enter the location :")
                    print ("_"*30)
                    #dictionary for store the data 
                    employee = {
                        "name": name,
                        "Id" : Id, 
                        "jop" : jop,
                        "salary": salary,
                        "history" : history,
                        "location":location
                        }
                    employees.append(employee)#store the list
            break 
        except :
            print ("Worng ! agian enter number ")   
    return 
#________________________________________________________
#the function use to edit employee 
def edit_employee ():
    #line work on search id 
    while True :
        print ("enter 0 for exit ")
        try:
            targit_id = int(input ("Enter ID employee for edit : "))
            if targit_id == 0 :
                break
        except ValueError :
            print ("Please enter value :")
            continue 
        #use loop choice the employees for id 
        found = False 
        for x in employees :
                if x["Id"] == targit_id :
                    found = True 
           #it give user enter postion for edit ent part 
                    print ("choice postion to change ") 
                    print("_"*30)
                    print ("1_change name ")
                    print ("2_change jop ")
                    print ("3_change salary")
                    print ("4_cange location ")
                    print ("5_cange history ")
                    print ("enter 0 for exit ")
                    print ("_"*30)
                #variable use to enter option for control 
                    postion_change = input("Enter the postion :")
            
                    if postion_change == '1':
                #for change name   
              #print the last name 
                        print (f"The last name :{x['name']}")  
                        new_name=input ("Enter the new name : ")
                        x['name'] = new_name 

            
                    elif postion_change == "2":
                #change jop 
                #print the last jop 
                        print (f"The last jop : {x['jop']}")
                        new_jop = input ("Enter the new jop : ")
                        x['jop'] = new_jop
           
                    elif postion_change == "3":
                #change the salary
                #more option for control for salary 
                    #print the last salary 
                        print (f"The last salary : {x['salary']}")
                        new_salary = input ("Enter new salary : ")
                        x['salary'] = new_salary 
                
                #change the  location 
                    elif postion_change == "4": 
                    #print the last location 
                        print (f"The last location {x['location']}")

                        new_location =input ("Enter the new location : ")
                        x['location'] = new_location
           
           #change the history 
                    elif postion_change == "5":
                    #print the last history 
                     
                        print (f"The last history : {x['history']}")
                    
                        new_history = input ("Enter new history : ")
                        x['history'] = new_history 
                

                    elif postion_change == "0":
                        break 
                    
            
                    else :
                        print ("try agin ")
        if not found :
            print ("the id employees not found ")

    return
#________________________________________________________use the function 
#function for search 
def search_employee ():
    while True :
        print ("_"*30)
        print ("Enter zero for exit ")
        try :
            search = int (input ("Entre the ID   :"))
        except ValueError : 
            print ("pleases enter number ")
            continue 
        if search == 0 :
            print ("Exiting search >>>>")
            break

        found = False 

        for l in employees :
            if l['Id'] == search :
                
                print (f"Name : {l['name']}")
                print (f"ID : {l['Id']}")
                print (f"Salary : {l['salary']}")
                print (f"Jop :{l['jop']}")
                print (f"History : {l['history']}")
                print (f"location: {l['location']}")
                found = True 
                break 
            
    
            if not found :
                
                print ("Not found employee ")

    return
#________________________________________________________
#fanction to delet employees 
def delet_employee ():
#vairable to serch id to delet
    while True :
        print ("_"*30)
        print ("Enter zero for exit ")#because exiting 
        #for not error in code 
        try :
            id_delet  = int (input ("Entre the ID   :"))
        except ValueError : 
            print ("pleases enter number ")
            continue 
        
        if id_delet  == 0 :#for exit 
            print ("Exiting search >>>>")
            break
        #use flag to search employee 
        found=False
        
        for i in employees :#loop to search the employees 
            
            if id_delet == i['Id'] :
                sure_delet= input (f"if you sure delet the employee{['name']} entre (y) if not enter (n)").lower()
                #for sure the user to delet 
                if sure_delet == "y":
                    
                    print("compleet delet >>>>>>>>")
                    employees.remove(i)
                    found = True 
                    break 
                else :
                    print ("ok not delet ")
                    break 
            if not found :
                print ("the ID employee not found ")
    return 
#________________________________________________________
#format the all employees 
def delet_all_employees ():
    #ask user for delet 
    ask_delet = input("Woring !!!!|You are sure delet the employees(y/n):").lower()
    if ask_delet == "y":
        employees.clear()
        print ("compleet the delet all ")
    else :
        print ("Ok not delet ")
#________________________________________________________
