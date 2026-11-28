# Repair Shop Management System

A Python-based repair shop management system designed to manage customers, repair orders, services, and business reports.

## Overview

This project provides a simple command-line system for managing the daily operations of a repair shop. It uses Python dictionaries to store and organize customer information, repair orders, and available services.

## Features

- **Customer Management:** Register new customers and store their contact information.
- **Order Management:** Create, search, and retrieve repair orders.
- **Service Management:** Display available repair services and their costs.
- **Order Status Tracking:** Update and track order statuses (`pending`, `repairing`, and `completed`).
- **Customer Reports:** Generate detailed reports for individual customers.
- **Business Reports:** Calculate total orders, order statuses, and completed revenue.
- **Active Orders:** Retrieve all pending and ongoing repair orders.
- **Revenue Calculation:** Calculate revenue from completed orders.

## Technologies Used

- Python 3
- Dictionaries
- Functions
- Loops and Conditional Statements
- String Formatting
- `enumerate()`

## Project Structure

```text
repair-shop-management/
│
├── repair_shop.py
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.x installed on your system.

### Installation

Clone the repository:

```bash
git clone https://github.com/Matin16-Tab/python-learning-projects.git
```

Navigate to the project directory:

```bash
cd python-learning-projects/repair-shop-management
```

### Run the Application

```bash
python repair_shop.py
```

## Data Management

The application currently stores data in Python dictionaries:

- `customers`: Stores customer IDs, names, and phone numbers.
- `orders`: Stores repair orders, customer references, device information, service IDs, statuses, and costs.
- `services`: Stores available repair services and their prices.

**Note:** Data is stored in memory and will not persist after the program terminates.

## Future Improvements

- Input validation and error handling.
- Persistent data storage using JSON or a database.
- Search and filtering improvements.
- A graphical user interface.
- More advanced reporting features.

## Learning Objectives

This project was developed to practice and combine Python programming concepts, including data structures, functions, loops, conditional logic, and modular problem-solving.

## Author

**Matin**

GitHub: [@Matin16-Tab](https://github.com/Matin16-Tab)
