import json
contact = {}
contactss = []
with open("contacts.json", 'r') as f:
    contactss = json.load(f)
def menu():
    print("1 add new contact")
    print("2 view all contacts ")
    print("3 search contact")
    print("4 update contact")
    print("5 delete contact")
    print("6 exit")
def add_contact(contactss):
    infos = ["name","phone","email"]
    contact["name"] = str(input("enter your name: "))
    contact["email"] = str(input("enter your email: "))
    contact["phone"] = str(input("enter your phone: "))
    try:
        with open("contacts.json",'x') as f:
            contactss.append(contact)
            json.dump(contactss, f,indent=4)
    except FileExistsError:
        contactss.append(contact)
def view_all_contacts(contactss):
    for contact in contactss:
        print("%-14s %-20s %-20s"%(contact["name"],contact["email"],contact["phone"]))
def search_contact(contactss):
    print("1 search by name")
    print("2 search by phone number")
    choice = int(input("enter your choice: "))
    if choice == 1:
        name = input("enter your name: ")
        for contact in contactss:
            if contact["name"] == name:
                print("%-14s %-20s %-20s" % (contact["name"], contact["email"], contact["phone"]))
            else:
                print("no such contact")
    elif choice == 2:
        no = input("enter your phone number: ")
        for contact in contactss:
            if contact["phone"] == no:
                print("%-14s %-20s %-20s"%(contact["name"],contact["email"],contact["phone"]))
            else:
                print("no such contact")
def update_contact(contactss):
    print("1 update name")
    print("2 update phone number")
    print("3 update email")
    choice = int(input("enter your choice: "))
    if choice == 1:
        name = input("enter your name: ")
        for contact in contactss:
            if contact["name"] == name:
                N_name = input("enter your new name: ")
                contact.update({"name": N_name})
            else:
                print("no such contact")
    elif choice == 2:
        no = input("enter your phone number: ")
        for contact in contactss:
            if contact["phone"] == no:
                N_contact = input("enter your new phone number: ")
                contact.update({"phone" : N_contact})
            else:
                print("no such contact")
    elif choice == 3:
        email = input("enter your email: ")
        for contact in contactss:
            if contact["email"] == email:
                N_email = input("enter your new email: ")
                contact.update({"email": N_email})
            else:
                print("no such contact")
def delete_contact(contactss):
    name = input("enter your name: ")
    for contact in contactss:
        if contact["name"] == name:
            contactss.remove(contact)
        else:
            print("no such contact")
while True:
    menu()
    choices = input("enter your choice: ")
    if choices == "1":
        add_contact(contactss)
    elif choices == "2":
        view_all_contacts(contactss)
    elif choices == "3":
        search_contact(contactss)
    elif choices == "4":
        update_contact(contactss)
    elif choices == "5":
        delete_contact(contactss)
    elif choices == "6":
        with open("contacts.json", 'w') as f:
            json.dump(contactss, f,indent=4)
        break
