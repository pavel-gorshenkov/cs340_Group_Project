from db_hardware_connection_ import hardware_store
import mysql.connector
from mysql.connector.errors import IntegrityError  

def display_products(hrdwr):
    products = hrdwr.get_all_products()
    print("\nAvailable Products:")
    for product in products:
        print(f"{product['productID']}: {product['productName']}, {product['productDescription']}")

def display_aisles(hrdwr):
    aisles = hrdwr.get_all_aisles()
    print("\nAvailable Aisles:")
    for aisle in aisles:
        print(f"{aisle['aisleID']}: {aisle['aisleDescription']}")

def display_bays(hrdwr):
    bays = hrdwr.get_all_bays()
    print("\nAvailable Bays:")
    for bay in bays:
        print(f"Bay ID - {bay['bayID']}: {bay['bayNumber']}, {bay['aisleID']}")

def display_homes(hrdwr):
    homes = hrdwr.get_all_homes()
    print("\nAvailable Home Locations:")
    for home in homes:
        print(f"{home['locationID']}: {home['productID']}, {home['bayID']}, {home['shelfQuantity']}")

def display_overhead(hrdwr):
    overhead_loc = hrdwr.get_all_overhead()
    print("\nAvailable Overhead Locations:")
    for overhead in overhead_loc:
        print(f"{overhead['overstockID']}: {overhead['productID']}, {overhead['bayID']}, {overhead['overstockQuantity']}")
    

def print_menu():
    print("\nFriendly Hardware Store Database")
    print("1. View all Products")
    print("2. View all Aisles ")
    print("3. View all Bays  ")
    print("4. View all HomeLocations")
    print("5. View all OverheadManagement")
    print("6. Insert new Home Location")
    print("7. Update existing Home Location  ")
    print("8. Delete Home Location")

    print("0. Exit")

def  main():
    db = mysql.connector.connect(
        host = "localhost",
        user = "gorshenp",
        password = "Nika2001!",
        database = "cs340_gorshenp"
    )

    hrdwr = hardware_store(db)

    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            display_products(hrdwr)
            

        elif choice == "2":
            display_aisles(hrdwr)

        
        elif choice == "3":
                    display_bays(hrdwr)

        
        elif choice == "4":
                    display_homes(hrdwr)
        
        
        elif choice == "5":
                    display_overhead(hrdwr)

            

        elif  choice == "6":



            print("Select an existing product ID# to insert into an existing Bay #")
            display_products(hrdwr)

            productID = input("productID: ")
            print("Select an existing bay ID# to insert into an existing Bay #")
            display_bays(hrdwr)

            bayID = input("bayID: ")
            
            shelfQuantity = input("Shelf quantity: ")

            try: 
                rowcount = hrdwr.insert_home(productID, bayID, shelfQuantity)
                print(f"\nSUCCESS: {rowcount} row(s) affected.")

            except IntegrityError:
                 
                print("\n[!] ERROR: Insertion failed.")
                print("[!] The productID or bayID you entered does not exist.")
                print("[!] Please use Options 1 and 3 to verify existing IDs first.")
            

        elif choice == "7":

            display_homes(hrdwr)

            locationID = int(input("location ID of product quantity you wish to update: "))
                        
            shelfQuantity = input("New shelf quantity: ")
            try:
                   
                rowcount = hrdwr.update_home(locationID, shelfQuantity)
                if rowcount == 0:
                    print("\n[!] No rows updated. Make sure that locationID exists (Check Option 4).")
                else:
                    print(f"\nSUCCESS: {rowcount} row(s) affected.")
            except IntegrityError:
                print("\n[!] ERROR: Update failed.")
                print("[!] The new productID or bayID you entered does not exist.")
                print("[!] Please use Options 1 and 3 to verify existing IDs first.")

        elif choice == "8":
            display_homes(hrdwr)
            locationID = int(input("locationID to delete: "))
            
            try:
                rowcount = hrdwr.delete_home(locationID)
                if rowcount == 0:
                    print("\n[!] No rows deleted. That locationID does not exist (Check Option 4).")
                else:
                    print(f"\nSUCCESS: {rowcount} row(s) affected.")
            except IntegrityError as e:
                print(f"\n[!] ERROR: Deletion failed. {e}")

        elif choice == "0":
            break

        else:

            print("Invalid option.")
    db.close()

if __name__ == "__main__":
    main()