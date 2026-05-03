#control the system 
import hr
import security 
security.login()
while True :
    print ("_"*35)
    print ("Show All Employees > 1")#show the all employees 

    print ("Find Employee > 2")

    print ("Add Employee > 3")

    print ("Edit Employee > 4")

    print ("Delet Empolyee > 5")

    print ("Delet All Employees > 6")

    print ("Change Password > 7")

    print ("Turn ON password > 8")

    print ("Turn Off password > 9")

    print ("Exit > 0")
    print ("_"*35)
#___________________________________________________
    choice_option = input ("Enter The option : ")

    if choice_option == "1":
        hr.show_all()
    elif choice_option == "2":
        hr.search_employee()
    elif choice_option == "3":
        hr.add_employees()
    elif  choice_option == "4":
        hr.edit_employee()
    elif choice_option == "5":
        hr.delet_employee()
    elif choice_option == "6":
        hr.delet_all_employees()
    elif choice_option == "7":
        security.change_password()
    elif choice_option == "8":
        security.on_password()
    elif choice_option == "9":
        security.off_password()
    elif  choice_option == "0":
        print ("Exiting >>>>>>>>>>>>>>...")
        break
    else :
        print ("Try Agin !!!")





