-- Project Group: 31
-- Group Members: Pavel Gorshenkov, Gregory Duncan
-- Project Step 2: Normalization DDL

SET FOREIGN_KEY_CHECKS=0;
SET AUTOCOMMIT = 0;


DROP TABLE IF EXISTS HomeLocations;
DROP TABLE IF EXISTS OverheadManagement;
DROP TABLE IF EXISTS Bays;
DROP TABLE IF EXISTS Aisles;
DROP TABLE IF EXISTS Products;

-- ------ Create first set of tables

CREATE TABLE Products (
    productID INT AUTO_INCREMENT UNIQUE NOT NULL,
    productName VARCHAR(100) NOT NULL,
    productDescription VARCHAR(255) NOT NULL,
    PRIMARY KEY (productID)
);


-- --------- Create Aisles Table
 
CREATE TABLE Aisles (
    aisleID INT AUTO_INCREMENT UNIQUE NOT NULL,
    aisleDescription VARCHAR(50) NOT NULL,
    PRIMARY KEY (aisleID)
);

-- ----------- Create Bays Table, which correspond to Aisles and Products

CREATE TABLE Bays (
    bayID INT AUTO_INCREMENT UNIQUE NOT NULL,
    bayNumber INT NOT NULL,
    aisleID INT NOT NULL,
    PRIMARY KEY (bayID),
    FOREIGN KEY (aisleID) REFERENCES Aisles(aisleID) ON DELETE CASCADE
);

-- ------------- Intersect Table HomeLocations

CREATE TABLE HomeLocations (
    locationID INT AUTO_INCREMENT UNIQUE NOT NULL,
    productID INT NOT NULL,
    bayID INT NOT NULL,
    shelfQuantity INT NOT NULL DEFAULT 0,
    PRIMARY KEY (locationID),
    FOREIGN KEY (productID) REFERENCES Products(productID) ON DELETE CASCADE,
    FOREIGN KEY (bayID) REFERENCES Bays(bayID) ON DELETE CASCADE
);

-- ------------- 2nd Interect Table OverheadManagement fascilitating many to many
-- ------------- relationships

CREATE TABLE OverheadManagement (
    overstockID INT AUTO_INCREMENT UNIQUE NOT NULL,
    productID INT NOT NULL,
    bayID INT NOT NULL,
    overstockQuantity INT NOT NULL DEFAULT 0,
    PRIMARY KEY (overstockID),
    FOREIGN KEY (productID) REFERENCES Products(productID) ON DELETE CASCADE,
    FOREIGN KEY (bayID) REFERENCES Bays(bayID) ON DELETE CASCADE
);

-- ---------- Insert Test Data (Hardware Products)

INSERT INTO Products (productName, productDescription) VALUES 
('8 Gallon Bucket', 'General purpose bucket'),
('Circular Saw Blades', 'Wood, Metal, 4 inch'),
('1-1/4 inch Valve', '1-1/4 inch Valve');

-- ------------ Insert Aisles

INSERT INTO Aisles (aisleID, aisleDescription) VALUES 
(12, 'Plumbing'),
(13, 'Plumbing'),
(17, 'Hardware'),
(45, 'Paint'),
(46, 'Paint'),
(66, 'Hardware');

-- --------------- Insert Bay Data

INSERT INTO Bays (bayNumber, aisleID) VALUES 
(2, (SELECT aisleID FROM Aisles WHERE aisleID = 17)),  -- Bay 2 is in Aisle 17 (Hardware) bayID 1
(4, (SELECT aisleID FROM Aisles WHERE aisleID = 66)),  -- Bay 4 is in Aisle 66 (Hardware) bayID 2
(8, (SELECT aisleID FROM Aisles WHERE aisleID = 46)),  -- Bay 8 is in Aisle 46 (Paint) bayID 3
(10, (SELECT aisleID FROM Aisles WHERE aisleID = 45)), -- Bay 10 is in Aisle 45 (Paint) bayID 4
(20, (SELECT aisleID FROM Aisles WHERE aisleID = 12)), -- Bay 20 is in Aisle 12 (Plumbing) bayID 5
(22, (SELECT aisleID FROM Aisles WHERE aisleID = 13)); -- Bay 22 is in Aisle 13 (Plumbing) bayID 6

-- ---------- Insert HomeLocation Data
-- shelfQuantity is calculated as totalQuantityOnHand minus overstockQuantity
INSERT INTO HomeLocations (productID, bayID, shelfQuantity) VALUES 
((SELECT productID FROM Products WHERE productName = '8 Gallon Bucket'), (SELECT bayID FROM Bays WHERE bayNumber = 10 AND aisleID = 45), 23), 
((SELECT productID FROM Products WHERE productName = 'Circular Saw Blades'), (SELECT bayID FROM Bays WHERE bayNumber = 2 AND aisleID = 17), 10),  
((SELECT productID FROM Products WHERE productName = '1-1/4 inch Valve'), (SELECT bayID FROM Bays WHERE bayNumber = 20 AND aisleID = 12), 25),
((SELECT productID FROM Products WHERE productName = '8 Gallon Bucket'), (SELECT bayID FROM Bays WHERE bayNumber = 20 AND aisleID = 12), 10); 

-- ------------- Test data for Overhead Management

INSERT INTO OverheadManagement (productID, bayID, overstockQuantity) VALUES 
((SELECT productID FROM Products WHERE productName = '8 Gallon Bucket'), (SELECT bayID FROM Bays WHERE bayNumber = 10 AND aisleID = 45), 20),
((SELECT productID FROM Products WHERE productName = 'Circular Saw Blades'), (SELECT bayID FROM Bays WHERE bayNumber = 2 AND aisleID = 17), 5),
((SELECT productID FROM Products WHERE productName = '1-1/4 inch Valve'), (SELECT bayID FROM Bays WHERE bayNumber = 20 AND aisleID = 12), 5);

SET FOREIGN_KEY_CHECKS=1;
COMMIT;