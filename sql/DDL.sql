Project Group: 31
Group Members: Pavel Gorshenkov, Gregory Duncan
Project Step 2: Normalization DDL

SET FOREIGN_KEY_CHECKS=0;
SET AUTOCOMMIT = 0;


DROP TABLE IF EXISTS HomeLocations;
DROP TABLE IF EXISTS OverheadManagement;
DROP TABLE IF EXISTS Bays;
DROP TABLE IF EXISTS Aisles;
DROP TABLE IF EXISTS Products;

------ Create first set of tables

CREATE TABLE Products (
    productID INT AUTO_INCREMENT UNIQUE NOT NULL,
    productName VARCHAR(100) NOT NULL,
    productDescription VARCHAR(255) NOT NULL,
    PRIMARY KEY (productID)
);


 --------- Create Aisles Table
 
CREATE TABLE Aisles (
    aisleID INT AUTO_INCREMENT UNIQUE NOT NULL,
    aisleDescription VARCHAR(50) NOT NULL,
    PRIMARY KEY (aisleID)
);

----------- Create Bays Table, which correspond to Aisles and Products

CREATE TABLE Bays (
    bayID INT AUTO_INCREMENT UNIQUE NOT NULL,
    bayNumber INT NOT NULL,
    aisleID INT NOT NULL,
    PRIMARY KEY (bayID),
    FOREIGN KEY (aisleID) REFERENCES Aisles(aisleID) ON DELETE CASCADE
);

-------------Intersect Table HomeLocations

CREATE TABLE HomeLocations (
    locationID INT AUTO_INCREMENT UNIQUE NOT NULL,
    productID INT NOT NULL,
    bayID INT NOT NULL,
    shelfQuantity INT NOT NULL DEFAULT 0,
    PRIMARY KEY (locationID),
    FOREIGN KEY (productID) REFERENCES Products(productID) ON DELETE CASCADE,
    FOREIGN KEY (bayID) REFERENCES Bays(bayID) ON DELETE CASCADE
);

------------- 2nd Interect Table OverheadManagement fascilitating many to many
------------- relationships

CREATE TABLE OverheadManagement (
    overstockID INT AUTO_INCREMENT UNIQUE NOT NULL,
    productID INT NOT NULL,
    bayID INT NOT NULL,
    overstockQuantity INT NOT NULL DEFAULT 0,
    PRIMARY KEY (overstockID),
    FOREIGN KEY (productID) REFERENCES Products(productID) ON DELETE CASCADE,
    FOREIGN KEY (bayID) REFERENCES Bays(bayID) ON DELETE CASCADE
);

---------- Insert Test Data (Hardware Products)

INSERT INTO Products (productName, productDescription) VALUES 
('8 Gallon Bucket', 'General purpose bucket'),
('Circular Saw Blades', 'Wood, Metal, 4 inch'),
('1-1/4 inch Valve', '1-1/4 inch Valve');

------------ Insert Aisles

INSERT INTO Aisles (aisleID, aisleDescription) VALUES 
(12, 'Plumbing'),
(13, 'Plumbing'),
(17, 'Hardware'),
(45, 'Paint'),
(46, 'Paint'),
(66, 'Hardware');

--------------- Insert Bay Data

INSERT INTO Bays (bayNumber, aisleID) VALUES 
(2, 17),  -- Bay 2 is in Aisle 17 (Hardware) bayID 1
(4, 66),  -- Bay 4 is in Aisle 66 (Hardware) bayID 2
(8, 46),  -- Bay 8 is in Aisle 46 (Paint) bayID 3
(10, 45), -- Bay 10 is in Aisle 45 (Paint) bayID 4
(20, 12), -- Bay 20 is in Aisle 12 (Plumbing) bayID 5
(22, 13); -- Bay 22 is in Aisle 13 (Plumbing) bayID 6

---------- Insert HomeLocation Data
-- shelfQuantity is calculated as totalQuantityOnHand minus overstockQuantity
INSERT INTO HomeLocations (productID, bayID, shelfQuantity) VALUES 
(1, 4, 23), -- Buckets in Aisle 45, Bay 10. 
(2, 1, 10),  -- Saw Blades in Aisle 17, Bay 2. 
(3, 5, 25), -- Valves in Aisle 12, Bay 20.
(1, 5, 10); -- NEW Bucket product inserted to showcase product location in multiple
       	    -- bays and one bay -> many products 

------------- Test data for Overhead Management

INSERT INTO OverheadManagement (productID, bayID, overstockQuantity) VALUES 
(1, 4, 20), -- Buckets overstock in Bay 10
(2, 1, 5),   -- Saw Blades overstock in Bay 2
(3, 5, 5);  -- Valves overstock in Bay 20

SET FOREIGN_KEY_CHECKS=1;
COMMIT;
