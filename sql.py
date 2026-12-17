
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "student.db"

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

# Create expanded student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS STUDENT (
    NAME TEXT,
    CLASS TEXT,
    SECTION TEXT,
    MARKS INTEGER,
    AGE INTEGER,
    GENDER TEXT,
    ATTENDANCE REAL,
    SEMESTER INTEGER,
    DEPARTMENT TEXT,
    CITY TEXT,
    EMAIL TEXT
)
""")

# Add missing columns if an older database already exists
existing_columns = {
    column[1] for column in cursor.execute(
        "PRAGMA table_info(STUDENT)"
    ).fetchall()
}

new_columns = {
    "AGE": "INTEGER",
    "GENDER": "TEXT",
    "ATTENDANCE": "REAL",
    "SEMESTER": "INTEGER",
    "DEPARTMENT": "TEXT",
    "CITY": "TEXT",
    "EMAIL": "TEXT"
}

for column, datatype in new_columns.items():
    if column not in existing_columns:
        cursor.execute(
            f"ALTER TABLE STUDENT ADD COLUMN {column} {datatype}"
        )

# Student records
students = [
    ("Mahi", "CSE", "A", 90, 21, "Female", 95.5, 5, "Computer Science", "Kanpur", "mahi@example.com"),
    ("Sarthak", "CSE", "A", 85, 21, "Male", 88.0, 5, "Computer Science", "Kanpur", "sarthak@example.com"),
    ("Abhishek", "CSE", "A", 100, 22, "Male", 98.0, 5, "Computer Science", "Lucknow", "abhishek@example.com"),
    ("Nidhi", "CSE", "A", 80, 20, "Female", 90.0, 5, "Computer Science", "Varanasi", "nidhi@example.com"),
    ("Khushi", "CSE", "A", 90, 21, "Female", 93.0, 5, "Computer Science", "Agra", "khushi@example.com"),
    ("Shobhit", "CSE", "A", 70, 22, "Male", 78.0, 5, "Computer Science", "Kanpur", "shobhit@example.com"),

    ("Rahul", "IT", "B", 88, 21, "Male", 92.0, 5, "Information Technology", "Delhi", "rahul@example.com"),
    ("Priya", "ECE", "A", 95, 20, "Female", 96.0, 5, "Electronics", "Jaipur", "priya@example.com"),
    ("Aman", "ME", "C", 76, 22, "Male", 82.0, 5, "Mechanical", "Kanpur", "aman@example.com"),
    ("Sneha", "CE", "B", 91, 21, "Female", 94.0, 5, "Civil", "Patna", "sneha@example.com"),
    ("Rohit", "CSE", "B", 67, 22, "Male", 75.0, 5, "Computer Science", "Noida", "rohit@example.com"),
    ("Anjali", "IT", "A", 89, 20, "Female", 91.0, 5, "Information Technology", "Agra", "anjali@example.com"),
    ("Vikas", "ECE", "C", 72, 21, "Male", 80.0, 5, "Electronics", "Delhi", "vikas@example.com"),
    ("Pooja", "CSE", "C", 96, 21, "Female", 97.0, 5, "Computer Science", "Varanasi", "pooja@example.com"),
    ("Karan", "ME", "A", 83, 22, "Male", 85.0, 5, "Mechanical", "Lucknow", "karan@example.com"),
    ("Riya", "CE", "A", 78, 20, "Female", 89.0, 5, "Civil", "Jaipur", "riya@example.com"),
    ("Arjun", "CSE", "B", 92, 21, "Male", 95.0, 5, "Computer Science", "Delhi", "arjun@example.com"),
    ("Neha", "IT", "C", 86, 20, "Female", 87.0, 5, "Information Technology", "Kanpur", "neha@example.com"),
    ("Deepak", "ECE", "B", 69, 22, "Male", 73.0, 5, "Electronics", "Patna", "deepak@example.com"),
    ("Simran", "CSE", "A", 98, 21, "Female", 99.0, 5, "Computer Science", "Noida", "simran@example.com"),
    ("Varun", "ME", "B", 81, 22, "Male", 84.0, 5, "Mechanical", "Agra", "varun@example.com"),
    ("Aisha", "IT", "A", 94, 20, "Female", 96.0, 5, "Information Technology", "Delhi", "aisha@example.com"),
    ("Mohit", "CE", "C", 65, 21, "Male", 70.0, 5, "Civil", "Lucknow", "mohit@example.com"),
    ("Kavya", "ECE", "A", 87, 21, "Female", 90.0, 5, "Electronics", "Kanpur", "kavya@example.com"),
    ("Rajat", "CSE", "C", 74, 22, "Male", 79.0, 5, "Computer Science", "Jaipur", "rajat@example.com"),
    ("Ishita", "IT", "B", 99, 20, "Female", 98.0, 5, "Information Technology", "Varanasi", "ishita@example.com"),
    ("Nikhil", "ME", "C", 77, 21, "Male", 81.0, 5, "Mechanical", "Patna", "nikhil@example.com"),
    ("Tanya", "CSE", "B", 93, 20, "Female", 94.0, 5, "Computer Science", "Agra", "tanya@example.com"),
    ("Aditya", "ECE", "C", 84, 22, "Male", 86.0, 5, "Electronics", "Noida", "aditya@example.com"),
    ("Meera", "CE", "A", 90, 21, "Female", 92.0, 5, "Civil", "Delhi", "meera@example.com"),
    ("Yash", "CSE", "A", 82, 21, "Male", 88.0, 5, "Computer Science", "Kanpur", "yash@example.com"),
    ("Diya", "IT", "C", 97, 20, "Female", 97.0, 5, "Information Technology", "Lucknow", "diya@example.com"),
    ("Rohan", "ECE", "B", 71, 22, "Male", 76.0, 5, "Electronics", "Jaipur", "rohan@example.com"),
    ("Sakshi", "CSE", "C", 89, 21, "Female", 93.0, 5, "Computer Science", "Varanasi", "sakshi@example.com"),
    ("Harsh", "ME", "A", 68, 22, "Male", 74.0, 5, "Mechanical", "Noida", "harsh@example.com"),
    ("Muskan", "CE", "B", 85, 20, "Female", 90.0, 5, "Civil", "Patna", "muskan@example.com"),
    ("Dev", "IT", "A", 91, 21, "Male", 95.0, 5, "Information Technology", "Agra", "dev@example.com"),
    ("Palak", "CSE", "B", 79, 20, "Female", 83.0, 5, "Computer Science", "Delhi", "palak@example.com"),
    ("Aryan", "ECE", "A", 88, 22, "Male", 91.0, 5, "Electronics", "Kanpur", "aryan@example.com"),
    ("Shreya", "CSE", "C", 96, 21, "Female", 98.0, 5, "Computer Science", "Lucknow", "shreya@example.com")
]

# Insert new records and update existing older records
for student in students:

    name, branch, section, marks, age, gender, attendance, semester, department, city, email = student

    existing = cursor.execute(
        "SELECT rowid FROM STUDENT WHERE EMAIL = ?",
        (email,)
    ).fetchone()

    if existing:
        continue

    old_record = cursor.execute("""
        SELECT rowid FROM STUDENT
        WHERE NAME = ? AND CLASS = ? AND SECTION = ?
        AND MARKS = ? AND (EMAIL IS NULL OR EMAIL = '')
        LIMIT 1
    """, (name, branch, section, marks)).fetchone()

    if old_record:
        cursor.execute("""
            UPDATE STUDENT
            SET AGE=?, GENDER=?, ATTENDANCE=?, SEMESTER=?,
                DEPARTMENT=?, CITY=?, EMAIL=?
            WHERE rowid=?
        """, (age, gender, attendance, semester,
              department, city, email, old_record[0]))

    else:
        cursor.execute("""
            INSERT INTO STUDENT
            (NAME, CLASS, SECTION, MARKS, AGE, GENDER,
             ATTENDANCE, SEMESTER, DEPARTMENT, CITY, EMAIL)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, student)

connection.commit()

# Display all records
print("Database created successfully!")

data = cursor.execute("SELECT * FROM STUDENT")

for row in data:
    print(row)

print("Total students:",
      cursor.execute("SELECT COUNT(*) FROM STUDENT").fetchone()[0])

connection.close()
