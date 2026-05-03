#password hr system 
my_password = "1234"
is_security_on = True 
def login():#it the fanction it one parts in the password and it ask the user on the [password ]
    global is_security_on
    if is_security_on == False: 
        return True#the line it chice the password on or off 

    while True:
        password = input("Password: ")
        if password != my_password:
            print("Wrong password, try again!")#the part is password 
        else:
            print("Welcome")
            return True 
#___________________________________________________
#change the password 
def change_password ():
    
    global my_password 
    print (" if yor wont Exit enter (0)")#to Exit 
    while True :
        chick_password = input ("Enter the old password : ")#the line chick the password 
        if chick_password == my_password :
            new_password = input ("Enter the new password : ")#enter the new password 
            chick_new_password = input ("Enter thr new password agin :")
            if new_password == chick_new_password :#the line compare the password 
                my_password = new_password 
                print ("complete the change the password ")
                break 
            else :
                print ("try agin the password one not equle two ")
        
        elif chick_password == "0":
            break 
        else :
            print (" Woring !!!!!!try agin to change !!")
#___________________________________________________
#off the password 
def off_password ():
    global is_security_on 
    
    while True :
            if is_security_on == False : #check the password on or folse
                print ("the password is false ")
                break 
            else:
                print ("enter 0 for exit " )
                off_password = input ("Enter the old password : ")#add security 
                
                if off_password == my_password :
                    is_security_on = False 
                    break 
                elif off_password=="0":
                    break 

                else :
                    print ("Woring !!! the password ")
    return 
#___________________________________________________
def on_password ():#on password 
    global is_security_on
    global my_password 
    
    while True :
        if is_security_on == True :
            print ("The password is on ")
            break 
        else :
           #make the password for on 
            make_password = input ("Make password  : ")
            make2_password =input ("return the password : ")
            if make_password == make2_password :
                my_password = make_password
                is_security_on = True 
                print("on the password ") 
                break 

            else :
                print ("Try agin _password one not equl the password two ")
    return 
#___________________________________________________
