# Phonebook Program

names = [] 
phone_numbers = []
num = 3   # Number of entries you want to store

# Taking input from user
for i in range(num):
    name = input("Name: ")
    phone_number = input("Phone Number: ")  # You can use int() if you want strictly numbers
    names.append(name)
    phone_numbers.append(phone_number)

# Displaying stored contacts
print("\nName\t\t\tPhone Number\n")
for i in range(num):
    print("{}\t\t\t{}".format(names[i], phone_numbers[i]))

# Searching a contact
search_term = input("\nEnter search term: ")

print("Search result:")
if search_term in names:
    index = names.index(search_term)
    phone_number = phone_numbers[index]
    print("Name: {}, Phone Number: {}".format(search_term, phone_number))
else:
    print("Name Not Found")
