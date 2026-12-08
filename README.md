# Library Management System

A terminal-based Library Management System built using Python and MySQL. This project allows users to manage a collection of books through various operations such as searching, issuing, returning, and adding books.

## Features

- Search for books in the library
- Issue available books
- Return issued books
- Add new books to the library
- Check whether a book is available or already issued

## Technologies Used

- Python 3
- MySQL
- mysql-connector-python

## How to Access the Project

### 1. Clone the repository

```bash
git clone https://github.com/Satyam-0710/Library_management_system.git
```

### 2. Navigate to the project folder

```bash
cd Library_management_system
```

### 3. Install the required package

```bash
pip install mysql-connector-python
```

### 4. Set up the database

- Open **MySQL Workbench**.
- Import the `Database.sql` file included in this repository.
- This will automatically create the **library** database and the **books** table with sample data.

### 5. Update database credentials

Open `library_module.py` and update your MySQL username and password according to your system.

### 6. Run the project

```bash
python library.py
```

> **Note:** Keep `library.py` and `library_module.py` in the same folder because the main program imports functions from `library_module.py`.

## Project Structure

```
Library_management_system/
│
├── library.py             # Main program
├── library_module.py      # Contains database functions
├── Database.sql           # Database structure and sample data
├── README.md
└── Statement.md
```

## Future Improvements

- Add user authentication (via university ID card)
- Include due dates and fine calculation
- Develop a graphical user interface
- Add separate options for librarians and students

## Learning Outcomes

Through this project, I practiced:

- Working with Python modules
- Creating reusable functions using `def`
- Implementing conditional statements and loops
- Connecting Python applications with MySQL databases
- Writing SQL queries for storing and managing data
- Using `mysql.connector` to establish communication between Python and MySQL

## Author

**Satyam Mishra**
