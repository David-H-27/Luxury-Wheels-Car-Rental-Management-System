# Luxury Wheels | Car Rental Management System

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Data%20Analysis-4479A1)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-GUI-2E8B57)
![OpenPyXL](https://img.shields.io/badge/OpenPyXL-Excel%20Export-217346)

## Project Overview

Luxury Wheels is a desktop car rental management application developed using Python, SQL and SQLite.

The project simulates the daily operations of a car rental company, combining relational database management, business performance monitoring, operational data processing and automated data export within a single application.

It was developed as an academic project during my Data Analyst training at Tokio School, with a focus on applying technical skills to a practical business scenario.

## Project Objectives

- Design and implement a relational database.
- Manage and maintain structured operational data.
- Apply SQL queries to retrieve, filter and aggregate information.
- Transform operational data into business performance indicators.
- Monitor vehicle availability and maintenance requirements.
- Automate data exports for further analysis and reporting.
- Develop a modular and user-friendly desktop application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development and business logic |
| SQL | Data retrieval, filtering, aggregation and manipulation |
| SQLite | Relational database management |
| Pandas | Data processing and export |
| CustomTkinter | Graphical user interface |
| OpenPyXL | Excel file generation |
| GitHub | Project documentation and version control |

## Business Dashboard

The application includes an operational dashboard that provides an overview of key business metrics.

![Business Dashboard](screenshots/dashboard.png)

### Key Performance Indicators

| KPI | Description |
|---|---|
| Available Vehicles | Number of vehicles currently available for rental |
| Registered Customers | Total number of customers in the database |
| Active Reservations | Number of reservations classified as active |
| Monthly Revenue | Revenue associated with the selected month and year |

The dashboard also includes:

- Month and year selection for revenue monitoring.
- Vehicle maintenance alerts.
- Operational indicators calculated from the SQLite database.

## Database Design

The application uses a relational SQLite database composed of five tables:

- `veiculos` — Vehicle information.
- `clientes` — Customer records.
- `reservas` — Rental reservations.
- `formas_pagamento` — Payment methods.
- `utilizadores` — Application users.

### Entity Relationship Diagram

![Database Schema](screenshots/database-schema.png)

The database structure incorporates primary keys, foreign keys and integrity constraints to maintain consistency across operational records.

The reservations table acts as the central entity connecting customers, vehicles and payment methods.

### SQL and Data Management

The project demonstrates the practical application of:

- Relational database modelling.
- Primary and foreign keys.
- Referential integrity.
- CRUD operations (Create, Read, Update and Delete).
- SQL JOIN operations.
- Subqueries.
- Aggregate functions, including COUNT and SUM.
- Date-based filtering.
- Parameterised SQL queries.

## Application Features

### Vehicle Management

Management of vehicle records, rental prices, availability and maintenance information.

![Vehicle Management](screenshots/vehicle-management.png)

### Reservation Management

Management of rental reservations, including customer and vehicle associations, rental periods, payment methods, total amounts and reservation status.

![Reservation Management](screenshots/reservation-management.png)

### Additional Features

- User authentication.
- Customer management.
- Payment method management.
- Vehicle availability monitoring.
- Maintenance alerts.

Additional screenshots:

- [Customer Management](screenshots/customer-management.png)
- [Payment Method Management](screenshots/payment-management.png)
- [Login Interface](screenshots/login.png)

## Data Export and Reporting

The application supports automated data export using Pandas and OpenPyXL, allowing operational records to be used in external analytical and reporting tools.

Available export formats:

- CSV (.csv)
- Microsoft Excel (.xlsx)

Supported datasets:

- Vehicles
- Customers
- Reservations
- Payment methods

### Export Interface

![Data Export](screenshots/data-export.png)

### Example of Exported Data

The following example shows reservation data exported to an Excel file.

![Excel Export](screenshots/excel-export.png)

This functionality enables further analysis using tools such as Excel, Power BI or Python.

## Project Structure

```text
luxury-wheels-car-rental/
│
├── assets/
│   └── imagens/
├── database/
│   ├── database.py
│   └── luxury_wheels.db
├── screenshots/
├── utilitarios/
│   └── exportacao.py
├── views/
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

The application automatically creates the `exports/` directory when data is exported.

## Installation and Usage

### Prerequisites

- Python 3.14
- Git (optional)

The application was developed and tested using Python 3.14.0 on Windows.

### 1. Clone the Repository

```bash
git clone https://github.com/David-H-27/Luxury-Wheels-Car-Rental-Management-System.git
cd Luxury-Wheels-Car-Rental-Management-System
```

Alternatively, download the repository as a ZIP file and extract its contents.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
python main.py
```

## Demo Credentials

The application does not support user registration through the graphical interface.

Use the following credentials to access the demonstration environment:

| Field | Value |
|---|---|
| Username | `david` |
| Password | `1234` |

These credentials are provided exclusively for demonstration purposes.

## Skills Demonstrated

- Python programming
- SQL querying and data manipulation
- Relational database design
- Data integrity management
- Business KPI development
- Operational data analysis
- Data processing with Pandas
- Automated data export
- Modular application development
- Technical documentation

## Future Improvements

Potential improvements include:

- Secure password hashing.
- Automatic reservation status updates based on rental dates.
- Additional analytical KPIs and historical performance charts.
- Advanced revenue and vehicle utilisation analysis.
- Integration with business intelligence tools.
- Automated testing.

## Project Notes

- This project was developed for educational and portfolio purposes.
- All customer, vehicle and reservation records are fictional demonstration data.
- Vehicle images are AI-generated illustrations.
- The application interface is in Portuguese.
- Database tables and source code retain their original Portuguese naming conventions.
- The current authentication system is intended for demonstration and is not suitable for production use.
- The application is not affiliated with any vehicle manufacturer.

## Author

**David Hering Ferreira**

Management Graduate | Junior Data Analyst

Developed during the Data Analyst training programme at Tokio School.

[LinkedIn](https://www.linkedin.com/in/david-ferreira-a2aa37380/) | [GitHub](https://github.com/David-H-27)
