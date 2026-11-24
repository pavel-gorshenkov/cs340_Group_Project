import sys
import os

# Add the 'src' directory to Python's path so it can find your class file
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from mysql.connector.errors import IntegrityError
from db_hardware_connection_ import hardware_store

# Database CRUD operation helper functions --
# --
# -- 


def display_products(hrdwr):
    products = hrdwr.get_all_products()
    print("Products Table:")
    print("\n")
    for product in products:
        print(f"ProductID {product['productID']}: {product['productName']}, {product['productDescription']}")

def display_aisles(hrdwr):
    aisles = hrdwr.get_all_aisles()
    print("\n")
    print("Aisles Table:")
    print("\n")

    for aisle in aisles:
        print(f"AisleID {aisle['aisleID']}: {aisle['aisleDescription']}")

def display_bays(hrdwr):
    bays = hrdwr.get_all_bays()
    print("\n")
    print("Bays Table:")
    print("\n")
    for bay in bays:
        print(f"BayID {bay['bayID']}: Bay Number {bay['bayNumber']}, Aisle Number {bay['aisleID']}")

def display_overhead(hrdwr):
    overhead_loc = hrdwr.get_all_overhead()
    print("\n")
    print("OverHeadManagement Table:")
    print("\n")

    for overhead in overhead_loc:
        print(f"OverstockID {overhead['overstockID']}: ProductID {overhead['productID']}, bayID {overhead['bayID']}, QTY {overhead['overstockQuantity']}")


def display_homes(hrdwr):
    homes = hrdwr.get_all_homes()
    print("\n")
    print("HomeLocations Table")
    print("\n")


    for home in homes:
        print(f"locationID {home['locationID']}: ProductID{home['productID']}, BayID {home['bayID']}, QTY {home['shelfQuantity']}")

# --- Testing CRUD operations for HomeLocations intersection table ---

def run_automated_tests():
    print("Starting Database Test Driver")

    

    try:
        hrdwr = hardware_store()
        db_name = hrdwr.db.database

        print(f"Success: Connected to MariaDB '{db_name}'")
    except Exception as e:

        print(f"Error: Failed to connect to the database. {e}")
        return

    product_id_number = 1
    bay_id_number = 1

    try:
        # --
        # TEST 1: VIEW (SELECT) ALL TABLES
        # --
        print("Test 1: Display all tables:")
        print("\n")
        display_products(hrdwr)
        display_aisles(hrdwr)
        display_bays(hrdwr)
        display_homes(hrdwr)
        display_overhead(hrdwr)
        print("\n")

        # -- Newline
        # TEST 2: Insert (CREATE)
        # -- 

        print("Test 2: Create operation - Insert")
        print(f"Inserting ProductID '{product_id_number}' into BayID '{bay_id_number}' with QTY: 30 ... ")

        insert_rowcount = hrdwr.insert_home(product_id_number, bay_id_number, 30)

        if insert_rowcount > 0:
            print(f"Successful insertion, {insert_rowcount} row(s) were inserted.")
        else:
            print("Error: No rows inserted")

        #Display current HomeLocations table to show the new entry(if added)
        display_homes(hrdwr)


        # --
        # Calculations to determine locationID of last Homelocation entry
        # --

        current_homes = hrdwr.get_all_homes()
        latest_entry = max(current_homes, key=lambda x: x['locationID'])
        location_id_number = latest_entry['locationID']

        # --
        # TEST 3: Update (UPDATE)
        # -- 
        print("\n")
        print("Test 3: Update Operation")
        print(f"Update locationID {location_id_number} shelf quantity to 80")

        update_row_count = hrdwr.update_home(location_id_number, 80)
        
        if update_row_count > 0:
            print(f"Success: {update_row_count} row(s) updated.")
        else:
            print("Error: No rows updated.")

        # -- 
        # Display updated list of HomeLocations
        # -- 

        display_homes(hrdwr)

        # -- 
        # Test 4: Delete Operation
        # --
        print("\n")
        print("Test 4: Delete Operation")
        delete_row_count = hrdwr.delete_home(location_id_number)

        if delete_row_count > 0:
            print(f"Success: {delete_row_count} row(s) deleted.")
        else:
            print("Error: No rows deleted.")

        # -- 
        # -- Display updated Homelocation list after Delete operation
        # --

        display_homes(hrdwr)

        # -- 
        # -- Failure Test Case
        # -- 
        
        print("\n Test 5: Testing intentional case failure:")
        print("Inserting a record with non-existent ProductID IE: 6402... ")
         # -- 
         # Wrapping in isolated try/catch block to sandbox simulated failure case
         # --
        try:  
            hrdwr.insert_home(6402, bay_id_number, 10)
            print("Error: incorrect database data insertion")
        
        except IntegrityError as e:
            print("Success: The database correctly blocked the faulty data insertion")
            print(f"Error: {e}")

    except IntegrityError as e: 
        print(f"\n Fatal integrity error: {e}")
        print("Ensure productID and bayID exist in the database")
    except Exception as e:
        print(f"Unexpected error: {e}")

    finally:
        print("\n")
        print("End of test driving suite")
        print("Database connection will close")


if __name__ == "__main__":
    run_automated_tests()


    