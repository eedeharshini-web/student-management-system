import json

FILE_NAME = "students.json"

# Load data
def load_data():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return []

# Save data
def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

# Add student
def add_student():
    students = load_data()

    id = input("Enter ID: ")

    # check duplicate ID
    for s in students:
        if s["id"] == id:
            print("ID already exists!")
            return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    students.append({
        "id": id,
        "name": name,
        "age": age,
        "course": course
    })

    save_data(students)
    print("Student added successfully!")

# View students
def view_students():
    students = load_data()

    if not students:
        print("No students found!")
        return

    print("\nID\tName\tAge\tCourse")
    print("--------------------------------")

    for s in students:
        print(f"{s['id']}\t{s['name']}\t{s['age']}\t{s['course']}")

# Search student
def search_student():
    students = load_data()
    id = input("Enter ID to search: ")

    for s in students:
        if s["id"] == id:
            print(s)
            return

    print("Student not found!")

# Update student
def update_student():
    students = load_data()
    id = input("Enter ID to update: ")

    for s in students:
        if s["id"] == id:
            s["name"] = input("Enter new name: ")
            s["age"] = input("Enter new age: ")
            s["course"] = input("Enter new course: ")

            save_data(students)
            print("Student updated!")
            return

    print("Student not found!")

# Delete student
def delete_student():
    students = load_data()
    id = input("Enter ID to delete: ")

    new_list = [s for s in students if s["id"] != id]

    if len(new_list) == len(students):
        print("Student not found!")
    else:
        save_data(new_list)
        print("Student deleted!")

# Menu
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")