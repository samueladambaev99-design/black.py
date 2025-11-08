import sqlite3

class Database:
    def __init__(self, db_name="school.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            grade TEXT
        )
        """)
        self.conn.commit()

    def close(self):
        self.conn.close()

class Student(Database):
    def __init__(self, name, age, grade):
        super().__init__()
        self.name = name
        self.age = age
        self.grade = grade

    def save(self):
        self.cursor.execute(
            "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
            (self.name, self.age, self.grade)
        )
        self.conn.commit()

    @classmethod
    def all(cls):
        db = cls("", 0, "")
        db.cursor.execute("SELECT * FROM students")
        result = db.cursor.fetchall()
        db.close()
        return result

    @classmethod
    def find_by_name(cls, name):
        db = cls("", 0, "")
        db.cursor.execute("SELECT * FROM students WHERE name=?", (name,))
        result = db.cursor.fetchall()
        db.close()
        return result

    @classmethod
    def update_grade(cls, student_id, new_grade):
        db = cls("", 0, "")
        db.cursor.execute("UPDATE students SET grade=? WHERE id=?", (new_grade, student_id))
        db.conn.commit()
        db.close()

    @classmethod
    def delete(cls, student_id):
        db = cls("", 0, "")
        db.cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
        db.conn.commit()
        db.close()

s1 = Student("Aizat", 14, "8A")
s2 = Student("Bob", 15, "9B")
s3 = Student("Sanjar", 13, "7C")
s1.save()

s2.save()
s3.save()

print("Все студенты:", Student.all())
print("Студенты по имени Bob:", Student.find_by_name("Bob"))

Student.update_grade(2, "10B")
print("После обновления Bob:", Student.all())

Student.delete(3)
print("После удаления Sanjar:", Student.all())
