class hardware_store:
    """
    Data access object for the friendly hardware store database
    """

    def __init__(self, db_connection):
       
        self.db = db_connection


     # SELECT queries for all tables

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

    

    def insert_home(self, productID, bayID, shelfQuantity):
       cursor = self.db.cursor()
       sql = """
       INSERT INTO HomeLocations (productID, bayID, shelfQuantity)
       VALUES(%s, %s, %s, %s)
       """
       cursor.execute(sql, (productID, bayID, shelfQuantity))
       self.db.commit()
       rowcount = cursor.rowcount
       cursor.close()
       return rowcount

    def update_home(self, productID, bayID, shelfQuantity):
       cursor = self.db.cursor()
       sql = """
       UPDATE HomeLocations
       SET productID, bayID, shelfQuantity
       WHERE id = %s
       """
       cursor.execute(sql, (productID, bayID, shelfQuantity))
       self.db.commit()
       rowcount = cursor.rowcount
       cursor.close()
       return rowcount

    def delete_home(self, productID, bayID, shelfQuantity):
           cursor = self.db.cursor()
           sql = """
           DELETE FROM HomeLocations
           WHERE id = %s
           """
           cursor.execute(sql, (productID, bayID, shelfQuantity))
           self.db.commit()
           rowcount = cursor.rowcount
           cursor.close()
           return rowcount

    
        
