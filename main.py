# contact
contacts = {}  

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email id: ")
    
    if name in contacts:
        print("Contact already exists.")
        return
    
    contacts[name] = {"phone": phone, "email": email}
    
    print("Contact added successfully")
    

def view_contacts():
    if len(contacts) == 0:
        print("No countacts found.")
        return
    
    for name, details in contacts.items():
        print("Name: ", name)
        print("Phone number: ", details["phone"])
        print("Email id: ", details["email"])
        print("---------------------------------------------")
        
        
def delete_contact():
    name = input("Enter name: ")
    
    if name in contacts:
        del contacts[name]
        print("Contact deleted succesfully")
    else:
        print("Contact not found")
        
        
def update_contact():
    name = input("Enter name: ")
    
    if name in contacts:            
        phone = input("Enter phone number: ")
        email = input("Enter email id: ")
        
        contacts[name]["phone"] = phone
        contacts[name]["email"] = email
        
        print("Contact updated succesfully")
    else:
        print("Contact not found")