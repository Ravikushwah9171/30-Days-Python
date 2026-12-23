phone_book={}

while True:
    print("....Phonebook.....")
    print("Press 1: Add Contact")
    print("Press 2: Search Contact")
    print("Press 3: Delete Contact")
    print("Press 4: Display Contact")
    print("Press 5: Exit")

    choice = input("Enter your choice")

    if choice =="1":
        name = input("enter your name")
        phone = input("Enter your phone") 
        phone_book[name] = phone
        print("Contact Addedd Successfully")
        
    elif choice=="2":
        name=input("Enter name to search")
        if name in phone_book:
            print(phone_book[name])
        else:
            print("Contact not found")    
    elif choice=="3":
        name=input("Enter name to delete")
        if name in phone_book:
            del phone_book[name]
            print("Contact Deleted Successfully")
        else:
            print("Contact not found")

    elif choice=="4":
        if phone_book:
            for name,phone in phone_book.items():
                print(name,":",phone)
        else:
            print("Phone book empty")
    elif choice=="5":
        print("Thank you for using phonebook"
        )
        break
    else:
        print("Invalid choice")