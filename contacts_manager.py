# TODO: Refactor choice 1 and choice 2, Ask the question about datas's scope and implemente other futures

def save_contacts_in_file(list_of_contacts):
    with open("contacts.txt", "w") as f:
        for contact in list_of_contacts:
            keys_list = list(contact)
            for field in contact:
                if keys_list.index(field) == 2:
                    f.write(contact[field])
                else:
                    f.write(contact[field] + ",")
            f.write("\n")


contacts_list = []
with open("contacts.txt", "r") as f:
    datas = f.read()
    contact = {}
    names_set = set()
    fields = ["name", "telephone", "email"]
    i = 0
    lines = datas.splitlines()
    for line in lines:
        datas = line.split(',')
        for data in datas:
            contact[fields[i]] = data
            if i == 0:
                names_set.add(data.lower())
            i = i + 1
            if ".com" in data:
                contacts_list.append(contact)
                i = 0
                contact = {}


print(
    "======= Contacts Manager ======= \n"
    "1. Add a contact \n"
    "2. Display contacts \n"
    "3. Search a contact \n"
    "4. Delete a contact \n"
    "5. Edit a contact \n"
    "6. Export to CSV \n"
    "7. Exit \n"
)
choice = int(input("Choose the number corresponding to your choice "))
if choice == 1:
    name = input("Enter the name of the contact owner ")
    if name.lower() not in names_set:
        telephone = input("Enter the telephone number of the contact owner ")
        email = input("Enter the email of the contact owner ")
        dictionary_contact = {
            "name": name,
            "telephone": telephone,
            "email": email
        }
        contacts_list.append(dictionary_contact)
        contacts_list.sort(key=lambda contact: contact["name"].lower())
        save_contacts_in_file(contacts_list)
    else:
        print("A contact already exist with the same name")
elif choice == 2:
    with open("contacts.txt", "r") as f:
        contacts = f.read()
        print(f"CONTACTS :\n{contacts}")
elif choice == 3:
    name = input("What's the name of the contact owner ? ")
    for contact in contacts_list:
        if contact["name"].lower() == name.lower():
            print(contact)
            break
        # else:
            # if contact.index()
            # print("Sorry, this contact doesn't exist")
            # break
    with open("contacts.txt", "r") as f:
        contacts = f.read()
        if name not in contacts:
            print("Sorry, this contact doesn't exist")
elif choice == 4:
    name = input("What's the name of the contact you want to delete ? ")
    filtred_contacts = list(
        filter(lambda contact: contact["name"].lower() != name.lower(), contacts_list))
    save_contacts_in_file(filtred_contacts)
    print("The contact is successfuly deleted !")
    with open("contacts.txt", "r") as f:
        contacts = f.read()
        if name not in contacts:
            print("Sorry, this contact doesn't exist")
elif choice == 7:
    print("See you letter")
