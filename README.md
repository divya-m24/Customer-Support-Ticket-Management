# Customer Support Ticket Management System

## Project Overview
A beginner-friendly Python command-line application for recording and managing customer support tickets. It helps a support team create tickets, search records, update ticket status and generate simple operational reports.

## Business Problem
Customer support teams receive issues such as login problems, payment failures, delivery delays and refund requests. Tracking these manually can be time-consuming. This project provides a simple ticket register.

## Features
- Create a ticket with a unique Ticket ID.
- Store customer details, issue category, description and date received.
- Assign High, Medium or Low priority.
- Track Open, In Progress, Pending and Resolved statuses.
- Search by Ticket ID, Customer ID, status or priority.
- Update ticket status.
- Require a resolution note before marking a ticket Resolved.
- Generate ticket counts, priority-wise unresolved backlog, daily ticket counts and resolved-ticket summary.
- Store records in a CSV file so data remains available after closing the program.
- Validate required fields, date format, priority and status.

## Technologies and Concepts
- Python 3
- CSV file handling
- Variables and data types
- Conditions and loops
- Lists and dictionaries
- Functions
- Searching and validation
- Basic date validation with `datetime`

## Project Structure
```text
Customer-Support-Ticket-Management/
├── main.py
├── tickets.csv
├── README.md
└── .gitignore
```

## Requirements
- Python 3.8 or later
- No external Python packages are required.

## How to Run
1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

## Menu Options
1. Create New Ticket
2. View All Tickets
3. Search Tickets
4. Update Ticket Status
5. Generate Reports
6. Exit

## Sample Data
The `tickets.csv` file contains 30 fictional sample tickets with different categories, priorities and statuses. New tickets are saved to the same file.

## Business Rules
- Ticket IDs are generated uniquely based on the existing records.
- Required customer and issue fields cannot be blank.
- Dates must use `YYYY-MM-DD`.
- Priority must be High, Medium or Low.
- Status must be Open, In Progress, Pending or Resolved.
- A ticket cannot be marked Resolved without a resolution note.
- Original ticket information is retained when its status is updated.

## Limitations
This is a local command-line learning project. It is designed for a single user and does not include login accounts, a web interface or a database server.

## Author
Add your name here before publishing.
