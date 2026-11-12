-- 
-- READ (SELECT) Queries for all tables
-- NOTE: Colon : character used to denote user input variables 
-- Data from the backend injected into the variables denoted by Colon ':'
-- 

-- View all Products
SELECT * FROM Products;

-- View all Aisles
SELECT * FROM Aisles;

-- View all Bays
SELECT * FROM Bays;

-- View all HomeLocations
SELECT * FROM HomeLocations;

-- View all OverheadManagement
SELECT * FROM OverheadManagement;

--
-- CRUD Operations for Friendly Neighborhood Hardware Store
--

-- Insert new locationID in HomeLocations
INSERT INTO HomeLocations (productID, bayID, shelfQuantity)
VALUES( :productIDInput, :bayIDInput, :shelfQuantityInput)   

-- Update ShelfQuantity in HomeLocations
UPDATE HomeLocations
SET shelfQuantity = :shelfQuantityInput
WHERE locationID = :locationIDInput

-- Delete locationID in HomeLocations
DELETE FROM HomeLocations
WHERE locationID = :locationIDInput