import csv
import os
from datetime import datetime

FILE_NAME = "tickets.csv"

VALID_PRIORITIES = ["High", "Medium", "Low"]
VALID_STATUSES = ["Open", "In Progress", "Pending", "Resolved"]

FIELDNAMES = [
    "ticket_id", "customer_id", "customer_name", "category",
    "description", "date_received", "priority", "status",
    "resolution_note"
]


def load_tickets():
    """Read tickets from the CSV file."""
    tickets = []

    if not os.path.exists(FILE_NAME):
        return tickets

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tickets.append(row)

    return tickets


def save_tickets(tickets):
    """Save all tickets to the CSV file."""
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(tickets)


def get_next_ticket_id(tickets):
    """Generate the next unique ticket ID."""
    highest_number = 0

    for ticket in tickets:
        ticket_id = ticket["ticket_id"]
        if ticket_id.startswith("T"):
            try:
                number = int(ticket_id[1:])
                if number > highest_number:
                    highest_number = number
            except ValueError:
                pass

    return "T" + str(highest_number + 1).zfill(3)


def valid_date(date_text):
    """Check that a date follows YYYY-MM-DD format."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def create_ticket(tickets):
    print("\n--- CREATE NEW TICKET ---")

    customer_id = input("Enter customer ID: ").strip()
    customer_name = input("Enter customer name: ").strip()
    category = input("Enter issue category: ").strip()
    description = input("Enter issue description: ").strip()
    date_received = input("Enter date (YYYY-MM-DD): ").strip()

    if not customer_id or not customer_name or not category or not description:
        print("Error: All fields are required.")
        return

    if not valid_date(date_received):
        print("Error: Invalid date. Use YYYY-MM-DD.")
        return

    priority = input("Enter priority (High/Medium/Low): ").strip().title()
    if priority not in VALID_PRIORITIES:
        print("Error: Invalid priority.")
        return

    ticket = {
        "ticket_id": get_next_ticket_id(tickets),
        "customer_id": customer_id,
        "customer_name": customer_name,
        "category": category,
        "description": description,
        "date_received": date_received,
        "priority": priority,
        "status": "Open",
        "resolution_note": ""
    }

    tickets.append(ticket)
    save_tickets(tickets)

    print("\nTicket created successfully!")
    print("Generated Ticket ID:", ticket["ticket_id"])


def display_ticket(ticket):
    print("-" * 55)
    print("Ticket ID       :", ticket["ticket_id"])
    print("Customer ID     :", ticket["customer_id"])
    print("Customer Name   :", ticket["customer_name"])
    print("Category        :", ticket["category"])
    print("Description     :", ticket["description"])
    print("Date Received   :", ticket["date_received"])
    print("Priority        :", ticket["priority"])
    print("Status          :", ticket["status"])
    print("Resolution Note :", ticket["resolution_note"] or "Not resolved yet")


def view_all_tickets(tickets):
    print("\n--- ALL SUPPORT TICKETS ---")

    if not tickets:
        print("No tickets available.")
        return

    for ticket in tickets:
        display_ticket(ticket)

    print("-" * 55)
    print("Total tickets:", len(tickets))


def search_tickets(tickets):
    print("\n--- SEARCH TICKETS ---")
    print("1. Search by Ticket ID")
    print("2. Search by Customer ID")
    print("3. Search by Status")
    print("4. Search by Priority")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        value = input("Enter Ticket ID: ").strip().upper()
        results = [t for t in tickets if t["ticket_id"].upper() == value]
    elif choice == "2":
        value = input("Enter Customer ID: ").strip().lower()
        results = [t for t in tickets if t["customer_id"].lower() == value]
    elif choice == "3":
        value = input("Enter status: ").strip().lower()
        results = [t for t in tickets if t["status"].lower() == value]
    elif choice == "4":
        value = input("Enter priority: ").strip().lower()
        results = [t for t in tickets if t["priority"].lower() == value]
    else:
        print("Invalid search option.")
        return

    if not results:
        print("No matching tickets found.")
    else:
        print("\nMatching tickets:", len(results))
        for ticket in results:
            display_ticket(ticket)


def update_ticket_status(tickets):
    print("\n--- UPDATE TICKET STATUS ---")
    ticket_id = input("Enter Ticket ID: ").strip().upper()

    for ticket in tickets:
        if ticket["ticket_id"].upper() == ticket_id:
            print("Current status:", ticket["status"])
            print("Available statuses:", ", ".join(VALID_STATUSES))

            new_status = input("Enter new status: ").strip().title()

            if new_status not in VALID_STATUSES:
                print("Error: Invalid status.")
                return

            if new_status == "Resolved":
                note = input("Enter resolution note: ").strip()
                if not note:
                    print("Error: A resolution note is required.")
                    return
                ticket["resolution_note"] = note

            ticket["status"] = new_status
            save_tickets(tickets)
            print("Ticket status updated successfully.")
            return

    print("Ticket ID not found.")


def generate_reports(tickets):
    print("\n--- SUPPORT TICKET REPORT ---")

    if not tickets:
        print("No ticket data available to generate reports.")
        return

    total = len(tickets)
    status_counts = {}
    priority_counts = {}
    daily_status_counts = {}

    for ticket in tickets:
        status = ticket["status"]
        priority = ticket["priority"]
        date = ticket["date_received"]

        status_counts[status] = status_counts.get(status, 0) + 1

        if status != "Resolved":
            priority_counts[priority] = priority_counts.get(priority, 0) + 1

        if date not in daily_status_counts:
            daily_status_counts[date] = {}
        daily_status_counts[date][status] = daily_status_counts[date].get(status, 0) + 1

    open_count = status_counts.get("Open", 0)
    in_progress_count = status_counts.get("In Progress", 0)
    pending_count = status_counts.get("Pending", 0)
    resolved_count = status_counts.get("Resolved", 0)

    print("\nGENERAL SUMMARY")
    print("Total tickets       :", total)
    print("Open tickets        :", open_count)
    print("In Progress tickets :", in_progress_count)
    print("Pending tickets     :", pending_count)
    print("Resolved tickets    :", resolved_count)

    print("\nPRIORITY-WISE UNRESOLVED BACKLOG")
    for priority in VALID_PRIORITIES:
        print(priority, ":", priority_counts.get(priority, 0))

    print("\nDAILY STATUS REPORT (GROUPED BY DATE RECEIVED)")
    for date in sorted(daily_status_counts):
        print(date, ":", end=" ")
        for status in VALID_STATUSES:
            count = daily_status_counts[date].get(status, 0)
            print(status + "=" + str(count), end="  ")
        print()

    print("\nRESOLVED TICKET SUMMARY")
    if resolved_count == 0:
        print("No tickets have been resolved yet.")
    else:
        for ticket in tickets:
            if ticket["status"] == "Resolved":
                print(ticket["ticket_id"], "-", ticket["customer_name"])


def show_menu():
    print("\n" + "=" * 48)
    print(" CUSTOMER SUPPORT TICKET MANAGEMENT SYSTEM")
    print("=" * 48)
    print("1. Create New Ticket")
    print("2. View All Tickets")
    print("3. Search Tickets")
    print("4. Update Ticket Status")
    print("5. Generate Reports")
    print("6. Exit")
    print("=" * 48)


def main():
    tickets = load_tickets()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            create_ticket(tickets)
        elif choice == "2":
            view_all_tickets(tickets)
        elif choice == "3":
            search_tickets(tickets)
        elif choice == "4":
            update_ticket_status(tickets)
        elif choice == "5":
            generate_reports(tickets)
        elif choice == "6":
            print("Thank you for using the Ticket Management System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
