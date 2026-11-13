import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def connect_to_database():

      #Credential variables loaded from .env into script

      db = mysql.connector.connect(
            host = os.getenv("DB_HOST"),
            user = os.getenv("DB_USER"),
            password = os.getenv("DB_PASSWORD"),
            database = os.getenv("DB_NAME"),
      )
      return db
     



class hardware_store:
    """
    Data access object for the friendly hardware store database
    """

    def __init__(self):
      #Call database connnection function to establish connection
      self.db = connect_to_database()

    def __del__(self):
         #Close the database connection when the program finishes
         if hasattr(self, 'db') and self.db.is_connected():
              self.db.close()

     # --
     # VIEW (SELECT) queries for all tables
     # --


    def get_all_products(self):
      cursor = self.db.cursor(dictionary=True)
      sql = """
      SELECT * FROM Products;
      """
      cursor.execute(sql)
      results = cursor.fetchall()
      cursor.close()
      return results

    def get_all_aisles(self):
          cursor = self.db.cursor(dictionary=True)
          sql = """
          SELECT * FROM Aisles;
          """
          cursor.execute(sql)
          results = cursor.fetchall()
          cursor.close()
          return results
    def get_all_bays(self):
          cursor = self.db.cursor(dictionary=True)
          sql = """
          SELECT * FROM Bays; 
          """
          cursor.execute(sql)
          results = cursor.fetchall()
          cursor.close()
          return results
    def get_all_homes(self):
          cursor = self.db.cursor(dictionary=True)
          sql = """
          SELECT * FROM HomeLocations;
          """
          cursor.execute(sql)
          results = cursor.fetchall()
          cursor.close()
          return results
    def get_all_overhead(self):
          cursor = self.db.cursor(dictionary=True)
          sql = """
          SELECT * FROM OverheadManagement;
          """
          cursor.execute(sql)
          results = cursor.fetchall()
          cursor.close()
          return results


      # --
      # CRUD operations for HomeLocations intersection table
      # --

    

    def insert_home(self, productID, bayID, shelfQuantity):
       cursor = self.db.cursor()
       sql = """
       INSERT INTO HomeLocations (productID, bayID, shelfQuantity)
       VALUES(%s, %s, %s)
       """
       cursor.execute(sql, (productID, bayID, shelfQuantity))
       self.db.commit()
       rowcount = cursor.rowcount
       cursor.close()
       return rowcount

    def update_home(self, locationID, shelfQuantity):
       cursor = self.db.cursor()
       sql = """
       UPDATE HomeLocations
       SET shelfQuantity = %s
       WHERE locationID = %s
       """
       cursor.execute(sql, (shelfQuantity, locationID))
       self.db.commit()
       rowcount = cursor.rowcount
       cursor.close()
       return rowcount

    def delete_home(self, locationID ):
           cursor = self.db.cursor()
           sql = """
           DELETE FROM HomeLocations
           WHERE locationID = %s
           """
           cursor.execute(sql, [locationID])
           self.db.commit()
           rowcount = cursor.rowcount
           cursor.close()
           return rowcount

    
        
