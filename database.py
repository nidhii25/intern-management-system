import sqlite3

DATABASE_NAME = "interns.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    # Interns Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Interns (
        intern_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        domain TEXT NOT NULL,
        duration INTEGER NOT NULL
    )
    """)

    # Mentors Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Mentors (
        mentor_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        specialization TEXT NOT NULL
    )
    """)
    # Attendance Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Attendance (
        attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
        intern_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        status TEXT NOT NULL,
        FOREIGN KEY (intern_id) REFERENCES Interns(intern_id)
    )
    """)
    # Mentor Assignment Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS MentorAssignments(
        assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        intern_id INTEGER NOT NULL,
        mentor_id INTEGER NOT NULL,
        FOREIGN KEY (intern_id) REFERENCES Interns(intern_id),
        FOREIGN KEY (mentor_id) REFERENCES Mentors(mentor_id)
    )
    """)
    connection.commit()
    connection.close()

    print("Tables created successfully.")


def add_intern(name, email, domain, duration):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO Interns(name, email, domain, duration)
    VALUES (?, ?, ?, ?)
    """, (name, email, domain, duration))

    connection.commit()
    intern_id = cursor.lastrowid
    connection.close()

    return intern_id


def get_all_interns():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM Interns")

    interns = cursor.fetchall()

    connection.close()

    return interns

def get_intern_by_id(intern_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM Interns
        WHERE intern_id = ?
        """,
        (intern_id,)
    )

    intern = cursor.fetchone()

    connection.close()

    return intern

def update_intern(intern_id, name, email, domain):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    UPDATE Interns
    SET
            name = ?,
            email = ?,
            domain = ?
        WHERE intern_id = ?
    """, (name, email, domain, intern_id))

    connection.commit()
    connection.close()

    print("Intern updated successfully.")


def delete_intern(intern_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    DELETE FROM Interns
    WHERE intern_id = ?
    """, (intern_id,))

    connection.commit()
    connection.close()

    print("Intern deleted successfully.")

def mark_attendance(intern_id, date, status):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO Attendance (intern_id, date, status)
        VALUES (?, ?, ?)
    """, (intern_id, date, status))

    connection.commit()
    connection.close()

    print("Attendance marked successfully.")

def assign_mentor(intern_id, mentor_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO MentorAssignments(intern_id, mentor_id)
        VALUES(?, ?)
    """, (intern_id, mentor_id))

    connection.commit()
    connection.close()

    print("Mentor assigned successfully.")

def add_mentor(name, specialization):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO Mentors(name, specialization)
        VALUES(?, ?)
    """, (name, specialization))

    connection.commit()
    connection.close()

    print("Mentor added successfully.")