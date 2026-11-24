# Friendly Neighborhood Hardware Store Management System

**Team:** Group 31 - Pavel Gorshenkov and Gregory Duncan  
**Date:** November 11, 2026  

## Project Description 
The Friendly Neighborhood Hardware Store Management System is a database-driven command-line, client-side application designed to track and manage store product locations and counts. The database management system implements a MariaDB relational database to manage `Products`, `Aisles`, `Bays`, `HomeLocations` (intersection table), and `OverheadManagement` (intersection table). The Python class 'hardware_store'  connects to the hardware store database to provide full CRUD (Create, Read, Update, Delete) capabilities for the HomeLocations intersection table - **ONLY**, ensuring users query and inventory management for selling locations, while maintaining databse object integrity and separation of concerns by abstracting away the interface logic in 'cli.py'.

## Prerequisites & Dependencies 
To run this application, your environment must have the following installed:
* **Python 3.x**
* **MariaDB** (or MySQL) server running locally or remotely.

## Virtual Environment Setup
Recommended that the developer run the project inside a Python virtual environment to isolate dependencies

1. **Create the virtual environment:**
 - Navigate to root directory and run 
 ```bash 
 python3 -m venv venv
```
2. **Activate the virtual environment:**
  - On Mac/Linux:
```bash 
  source venv/bin/activate
```
 - On Windows:
```bash
  venv\Scripts\activate
```
3. Install Requirements:

 - This project relies on mysql-connector-python, and python-dotenv for database connection and variable management(database credentials). Install both by running the bash command:

 ```bash
 pip install -r requirements.txt
 ```


## Database Setup
This project uses MariaDB and requires the hardware store schema/tables to be initialized before running the application.
1. **Initialize Schema** Log into a local instance of a MariaDB server
2. **Execute SQL files:** Navigate to the `sql/` directory and run DDL and DML files to build/populate the tables.

```sql 
source sql/DDL.sql;
source sql/DML.sql;
```
3. **Reminder to install required Python connector(If you haven't already)** 

4. **Automated Testing Driver**

Run the following command from the parent directory:

## Configure Environment Variables (.env.example file)
1. **Locate .env.example file in root directory**
2. **Duplicate file and rename copy to .env**
3. Open the .env file and populate the fields with your MariaDB credentials

```Plaintext
DB_HOST=localhost
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=your_database_name
```


## Run the Application

```bash
python3 tests/test_driver.py
``` 
 - This script will connect to the database, insert a test record with the required VIEW operations for all data tables, facilitate CRUD operations (ONE) intersection table(`HomeLocations`) and print the changed database state to the terminal.

## Expected Output

- The scripted driver will output a log verifying the database connection. The driver will perform and print results for:

**VIEW(SELECT)**: Queries across all hardware_store class/module-assisted select operations for tables: Products, Aisles, Bays, HomeLocations and OverheadManagement.
**CRUD Operations** (HomeLocations only): Create, Read, Update, Delete operations on HomeLocations intersection table.

 - Sample run will be documented in:
 ``` bash 
 docs/CLI_OUT.txt file.
 ```


## Acknowledgments

Database project and all corresponding documentation are original works created in equal collaboration by Pavel Gorshenkov and Gregory Duncan.

**Course Material**: Adapted from templates and assignment specifications from material specific to OSU's Intro to Databases - CS340 - 400. More specifically, course content relevant to material from weeks 1 - 7.

**AI-Assistance**: Google's Gemini was utilized as coding/debugging assistant during development. Prompts were submitted to assist with executing project scoring rubric requirements. Gemini assisted in resolving version-control configuration and brain-storming solutions to feedback provided by course graders and student reviews. 
