import random
from datetime import datetime

from bson import ObjectId
from faker import Faker
from pymongo import MongoClient

fake = Faker("ru_RU")
random.seed(42)

DEPARTMENTS = [
    "Информатика", "Математика", "Физика", "Химия", "Биология",
    "Экономика", "Юриспруденция", "Лингвистика", "История", "Философия",
]

POSITIONS = ["assistant", "lecturer", "senior_lecturer", "docent", "professor"]
STATUSES = ["active", "active", "active", "active", "graduated", "expelled", "academic_leave"]


def generate_groups(db, count=30):
    groups = []
    for i in range(count):
        dept = random.choice(DEPARTMENTS)
        course = random.randint(1, 4)
        group_id = f"{dept[:3].upper()}-{course}{i:02d}"
        groups.append({
            "_id": group_id,
            "name": f"Группа {group_id}",
            "department": dept,
            "course": course,
        })
    db.groups.insert_many(groups)
    print(f"  groups: {len(groups)} записей")
    return [g["_id"] for g in groups]


def generate_students(db, group_ids, count=5000):
    students = []
    for i in range(count):
        student_id = f"SB-{2020 + random.randint(0, 5)}-{i:05d}"
        students.append({
            "_id": student_id,
            "firstName": fake.first_name(),
            "lastName": fake.last_name(),
            "middleName": fake.middle_name(),
            "groupId": random.choice(group_ids),
            "enrollmentYear": 2020 + random.randint(0, 5),
            "email": fake.email(),
            "status": random.choice(STATUSES),
        })
        if len(students) >= 1000:
            db.students.insert_many(students)
            students = []
    if students:
        db.students.insert_many(students)
    print(f"  students: {count} записей")


def generate_courses(db, count=60):
    courses = []
    for i in range(count):
        dept = random.choice(DEPARTMENTS)
        courses.append({
            "code": f"{dept[:3].upper()}-{i:03d}",
            "name": fake.catch_phrase(),
            "credits": random.randint(1, 8),
            "department": dept,
            "semester": random.randint(1, 8),
        })
    db.courses.insert_many(courses)
    print(f"  courses: {len(courses)} записей")
    return list(db.courses.find({}, {"_id": 1}))


def generate_teachers(db, count=80):
    teachers = []
    for i in range(count):
        teachers.append({
            "firstName": fake.first_name(),
            "lastName": fake.last_name(),
            "middleName": fake.middle_name(),
            "department": random.choice(DEPARTMENTS),
            "position": random.choice(POSITIONS),
            "email": fake.email(),
        })
    db.teachers.insert_many(teachers)
    print(f"  teachers: {len(teachers)} записей")
    return list(db.teachers.find({}, {"_id": 1}))


def generate_grades(db, student_ids, course_docs, teacher_docs, count=50000):
    course_ids = [c["_id"] for c in course_docs]
    teacher_ids = [t["_id"] for t in teacher_docs]
    grades = []
    for i in range(count):
        grades.append({
            "studentId": random.choice(student_ids),
            "courseId": random.choice(course_ids),
            "teacherId": random.choice(teacher_ids),
            "grade": random.randint(2, 5),
            "date": fake.date_time_between(start_date="-3y", end_date="now"),
            "semester": random.randint(1, 8),
        })
        if len(grades) >= 1000:
            db.grades.insert_many(grades)
            grades = []
    if grades:
        db.grades.insert_many(grades)
    print(f"  grades: {count} записей")


def main():
    client = MongoClient("mongodb://localhost:27017/")
    db = client.university

    for coll in ["grades", "students", "groups", "courses", "teachers"]:
        db[coll].delete_many({})
    print("Существующие данные очищены.\n")

    print("Генерация данных:")
    group_ids = generate_groups(db)
    generate_students(db, group_ids)
    student_ids = [s["_id"] for s in db.students.find({}, {"_id": 1})]
    course_docs = generate_courses(db)
    teacher_docs = generate_teachers(db)
    generate_grades(db, student_ids, course_docs, teacher_docs)

    print("\nГенерация завершена.")
    client.close()


if __name__ == "__main__":
    main()
