Cinema Management System — Version 2.0

A Python-based cinema management system designed to manage movies, customers, screenings, and ticket reservations through a menu-driven interface.

Overview

Version 2.0 improves the original Cinema Management System with more complete reservation management, customer records, reporting features, and input validation.

The project focuses on structured data management, reusable functions, and reliable handling of invalid user input.

Features

- Add and manage movies
- Register and manage customers
- Create and display movie screenings
- Manage screening capacity and available seats
- Book tickets for customers
- Cancel existing reservations
- Prevent reservations beyond available capacity
- Prevent repeated cancellation from incorrectly restoring seats
- View customer reservation history
- Search movies by name
- Generate cinema management reports
- Validate numeric user input
- Handle invalid input using exception handling

Technologies

- Python 3
- Dictionaries
- Functions and parameters
- Loops and conditional statements
- Input validation
- Exception handling ("try" / "except")

How to Run

1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Open a terminal in the project directory.
4. Run:

python cinema_management.py

Project Structure

Cinema-Management-System/
├── cinema_management.py
└── README.md

Data Management

The application uses Python dictionaries to store movies, screenings, customers, and reservations.

All data is currently stored in memory. Information is not permanently saved after the program exits.

Version History

Version 2.0

- Improved reservation management
- Added customer reservation history
- Added movie search and reporting features
- Improved input validation
- Added safer numeric input handling
- Improved error handling and reservation cancellation logic

Version 1.0

Initial implementation of the Cinema Management System.

Future Improvements

- Database integration
- Permanent data storage
- Graphical user interface
- User authentication
- Online ticket booking

Author

Matin16-Tab

GitHub: https://github.com/Matin16-Tab
