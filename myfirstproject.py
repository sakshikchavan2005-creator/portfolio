# myfirstproject
from main import add_contact, view_contacts, delete_contact, update_contact

while True:
    print("\n------CONTACT MANAGEMENT SYSTEM-----")
    print("1. Add contact   \n2. View contacts   \n3. Delete contact   \n4. Update contact   \n5. Exit")
    
    choice = int(input("Enter your choice: ")) 
    
    if choice == 1:
        add_contact()        
    elif choice == 2:
        print("\nCONTACTS")
        print("---------------------------------------------")
        view_contacts()
    elif choice == 3:
        delete_contact()
    elif choice == 4:
        update_contact()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid choice")