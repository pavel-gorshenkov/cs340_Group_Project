# Friendly Neighborhood Hardware Store Management System

**Team:** Group 31 - Pavel Gorshenkov and Gregory Duncan  
**Date:** November 05, 2026  

## Project Description 
The Friendly Neighborhood Hardware Store Management System is a database-driven command-line, client-side application designed to track and manage store product locations and counts. The database management system implements a MariaDB relational database to manage `Products`, `Aisles`, `Bays`, `HomeLocations` (intersection table), and `OverheadManagement` (intersection table). The Python class 'hardware_store'  connects to this database to provide full CRUD (Create, Read, Update, Delete) capabilities, ensuring users can accurately query and maintain where products are shelved on the sales floor, while maintaing databse object integrity and separation of concerns by abstracting away the interface logic in 'cli.py'.

## Prerequisites & Dependencies 
To run this application, your environment must have the following installed:
* **Python 3.x**
* **MariaDB** (or MySQL) server running locally or remotely.
* **mysql-connector-python**: The official Python driver for MySQL/MariaDB. Install it via pip:
  ```bash
  pip install mysql-connector-python
  ```

## Acknowledgments

Database project and all corresponding documentation are original works created in equal collaboration by Pavel Gorshenkov and Gregory Duncan.
