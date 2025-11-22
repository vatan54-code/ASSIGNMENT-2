#Name: Vatan Chavke
#Enrollment: 0157AL231225
#Batch: 5
#Batch Time: 10:30-12:10 AM


# Student Management System


students = {}  # Store all student data
current_user = None  # Track the logged-in user


def register():
    print("\n--- Student Registration ---")
    username = input("Enter username: ")
    if username in students:
        print("Username already exists! Please try a different one.")
        return

    password = input("Enter password: ")
    name = input("Enter full name: ")
    age = input("Enter age: ")
    gender = input("Enter gender: ")
    email = input("Enter email: ")
    phone = input("Enter phone number: ")
    course = input("Enter course: ")
    roll_no = input("Enter roll number: ")
    address = input("Enter address: ")
    year = input("Enter year of study: ")

    students[username] = {
        "password": password,
        "name": name,
        "age": age,
        "gender": gender,
        "email": email,
        "phone": phone,
        "course": course,
        "roll_no": roll_no,
        "address": address,
        "year": year
    }

    print(f"\nStudent '{name}' registered successfully!\n")


def login():
    global current_user
    print("\n--- Login ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in students and students[username]["password"] == password:
        current_user = username
        print(f"\nLogin successful! Welcome, {students[username]['name']}.\n")
    else:
        print("Invalid username or password.\n")


def show_profile():
    global current_user
    if not current_user:
        print("Please login first!\n")
        return

    print("\n--- Student Profile ---")
    user_data = students[current_user]
    for key, value in user_data.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")
    print("----------------------------\n")


def update_profile():
    global current_user
    if not current_user:
        print("Please login first!\n")
        return

    print("\n--- Update Profile ---")
    user_data = students[current_user]
    for key in user_data:
        if key != "password":
            new_value = input(f"Enter new {key} (leave blank to keep unchanged): ")
            if new_value.strip() != "":
                user_data[key] = new_value

    print("Profile updated successfully!\n")


def logout():
    global current_user
    if current_user:
        print(f"\n{students[current_user]['name']} logged out successfully!\n")
        current_user = None
    else:
        print("No user is currently logged in.\n")


def main():
    while True:
        print("========== Student System ==========")
        print("1. Register")
        print("2. Login")
        print("3. Show Profile")
        print("4. Update Profile")
        print("5. Logout")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            show_profile()
        elif choice == "4":
            update_profile()
        elif choice == "5":
            logout()
        elif choice == "6":
            print("Exiting system... Goodbye!")
            break
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()

