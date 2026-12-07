# Problem 1
# Make list:
numbers = []

# Enter Value
value = float(input('Enter Value Here: '))

# Ask for Values until 0 is entered
while value != 0:
    numbers.append(value)
    value = float(input("Enter value (or 0 to end): "))

# Print the list
print(numbers)

# Find range
if len(numbers) > 0:
    highest = numbers[0]
    lowest = numbers[0]

    for number in numbers:
        if number > highest:
            highest = number
        if number < lowest:
            lowest = number

    number_range = highest - lowest
    print("Range = ", number_range)

#Problem 2

# Dictionary:

inventory = {}

# Set up Menu:
choice = 0
while choice !=7:
    print("CAMPUS TECHNOLOGY INVENTORY")
    print("1. Look up equipment")
    print("2. Add new equipment")
    print("3. Change equipment quantity")
    print("4. Delete equipment")
    print("5. Display complete inventory")
    print("6. Display reorder report")
    print("7. Quit")

    choice = int(input("Enter your choice (1-7): "))
# Set Up Item 1-7 Outputs

# Item 1 (Look up equipment)
    if choice == 1:
        equipment = input("Enter equipment name: ")
        if equipment in inventory:
            print("Quantity available:", inventory[equipment])
        else:
            print("Equipment not found.")
# Item 2 (Add new equipment)
    elif choice == 2:
        equipment = input("Enter new equipment name: ")
        quantity = int(input("Enter quantity available: "))
        inventory[equipment] = quantity
        print("Equipment added")
# Item 3 (Change equipment quantity)
    elif choice == 3:
        equipment = input("Enter equipment name: ")
        if equipment in inventory:
            quantity = int(input("Enter new quantity: "))
            inventory[equipment] = quantity
            print("Quantity updated.")
        else:
            print("Equipment not found.")

# Item 4 (Delete equipment)
    elif choice == 4:
        equipment = input("Enter equipment name to delete: ")
        if equipment in inventory:
            clean_inventory = {}
            for key, value in inventory.items():
                if key != equipment:
                    clean_inventory[key] = value
            inventory = clean_inventory
            print("Equipment removed from inventory.")
        else:
            print("Equipment not found.")
# Item 5 (Display complete inventory)
    elif choice == 5:
        print("Complete Inventory:")
        for equipment, quantity in inventory.items():
            print(equipment,":", quantity)
#Item 6 (Display reorder report)
    elif choice == 6:
        print("Reorder Report:")
        for equipment, quantity in inventory.items():
            if quantity < 5:
                print(equipment, "needs reorder.")
#Item 7 (Quit)
    elif choice == 7:
        print("Quitting Program.")

