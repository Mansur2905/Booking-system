# Bright Minds Academy. Equipment Booking System
# Date format used: mm/dd/yyyy (e.g., 04/22/2026)

equipment_list = []
bookings = []

# Add equipment

def add_equipment():
    print("\n--- Add New Equipment ---")
    eq_name = input("Enter equipment name (e.g., 'Laptop 1'): ").strip()

    if eq_name == "":
        print("Error: Equipment name cannot be blank.")
    elif eq_name.lower() in [e.lower() for e in equipment_list]:
        print("Error: This equipment already exists.")
    else:
        equipment_list.append(eq_name)
        print(f"Success: '{eq_name}' has been added to the system.")

# Add booking

def record_booking():
    print("\n--- Record a Booking ---")
    if not equipment_list:
        print("Error: No equipment available. Please add equipment first.")
        return

    print("Available Equipment:", ", ".join(equipment_list))
    eq_name = input("Enter equipment name to book: ").strip()

    # Validate equipment exists
    if eq_name.lower() not in [e.lower() for e in equipment_list]:
        print("Error: Equipment not found in the system.")
        return

    student_name = input("Enter student name: ").strip()
    if student_name == "":
        print("Error: Student name cannot be blank.")
        return

    date = input("Enter date (mm/dd/yyyy, e.g., 04/22/2026): ").strip()
    if date == "":
        print("Error: Date cannot be blank.")
        return

    # Check for double booking
    for b in bookings:
        if b['equipment'].lower() == eq_name.lower() and b['date'] == date:
            print(f"Error: '{eq_name}' is already booked on {date} by {b['student']}.")
            return

    # Record the booking
    booking_record = {
        "equipment": eq_name,
        "student": student_name,
        "date": date
    }
    bookings.append(booking_record)
    print("Success: Booking recorded successfully!")

# View booking

def view_bookings():
    print("\n--- All Booking Records ---")
    if not bookings:
        print("No bookings found.")
    else:
        for index, b in enumerate(bookings, 1):
            print(f"{index}. Equipment: {b['equipment']} | Student: {b['student']} | Date: {b['date']}")

# Search for booking

def search_bookings():
    print("\n--- Search Bookings ---")
    query = input("Enter student name or equipment name to search: ").strip().lower()

    if query == "":
        print("Error: Search query cannot be blank.")
        return

    results = []
    for b in bookings:
        if query in b['student'].lower() or query in b['equipment'].lower():
            results.append(b)

    if not results:
        print("No bookings found matching your search.")
    else:
        print(f"\nSearch results for '{query}':")
        for b in results:
            print(f"- Equipment: {b['equipment']} | Student: {b['student']} | Date: {b['date']}")

# Main menu

def main_menu():
    while True:
        print("\n" + "=" * 40)
        print(" Bright Minds Academy Booking System")
        print("=" * 40)
        print("1. Add new equipment")
        print("2. Record a booking")
        print("3. View booking records")
        print("4. Search bookings")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_equipment()
        elif choice == '2':
            record_booking()
        elif choice == '3':
            view_bookings()
        elif choice == '4':
            search_bookings()
        elif choice == '5':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please enter a number between 1 and 5.")


# Run the program
if __name__ == "__main__":
    main_menu()

