from bson import ObjectId
from datetime import datetime

from app.db import get_db


def list_students(limit=20, skip=0):
    db = get_db()
    return list(db.students.find().skip(skip).limit(limit))


def find_student(student_id):
    db = get_db()
    return db.students.find_one({"_id": student_id})


def find_students_by_group(group_id):
    db = get_db()
    return list(db.students.find({"groupId": group_id}))


def add_student(student_id, first_name, last_name, middle_name, group_id, enrollment_year, email):
    db = get_db()
    doc = {
        "_id": student_id,
        "firstName": first_name,
        "lastName": last_name,
        "middleName": middle_name,
        "groupId": group_id,
        "enrollmentYear": enrollment_year,
        "email": email,
        "status": "active",
    }
    db.students.insert_one(doc)
    return doc


def update_student_status(student_id, new_status):
    db = get_db()
    result = db.students.update_one({"_id": student_id}, {"$set": {"status": new_status}})
    return result.modified_count


def delete_student(student_id):
    db = get_db()
    result = db.students.delete_one({"_id": student_id})
    return result.deleted_count


def get_student_grades(student_id):
    db = get_db()
    pipeline = [
        {"$match": {"studentId": student_id}},
        {"$lookup": {
            "from": "courses",
            "localField": "courseId",
            "foreignField": "_id",
            "as": "course",
        }},
        {"$unwind": "$course"},
        {"$project": {
            "courseName": "$course.name",
            "courseCode": "$course.code",
            "grade": 1,
            "date": 1,
            "semester": 1,
        }},
        {"$sort": {"semester": 1, "date": 1}},
    ]
    return list(db.grades.aggregate(pipeline))


def add_grade(student_id, course_code, grade_value, semester):
    db = get_db()
    course = db.courses.find_one({"code": course_code})
    if not course:
        return None
    teachers = list(db.teachers.find().limit(1))
    if not teachers:
        return None
    doc = {
        "studentId": student_id,
        "courseId": course["_id"],
        "teacherId": teachers[0]["_id"],
        "grade": grade_value,
        "date": datetime.now(),
        "semester": semester,
    }
    db.grades.insert_one(doc)
    return doc


def avg_grade_student(student_id):
    db = get_db()
    pipeline = [
        {"$match": {"studentId": student_id}},
        {"$group": {"_id": None, "avg": {"$avg": "$grade"}, "count": {"$sum": 1}}},
    ]
    result = list(db.grades.aggregate(pipeline))
    return result[0] if result else None


def avg_grade_by_group(group_id):
    db = get_db()
    student_ids = [s["_id"] for s in db.students.find({"groupId": group_id}, {"_id": 1})]
    if not student_ids:
        return None
    pipeline = [
        {"$match": {"studentId": {"$in": student_ids}}},
        {"$group": {"_id": None, "avg": {"$avg": "$grade"}, "count": {"$sum": 1}}},
    ]
    result = list(db.grades.aggregate(pipeline))
    return result[0] if result else None


def avg_grade_by_course(course_code):
    db = get_db()
    course = db.courses.find_one({"code": course_code})
    if not course:
        return None
    pipeline = [
        {"$match": {"courseId": course["_id"]}},
        {"$group": {"_id": None, "avg": {"$avg": "$grade"}, "count": {"$sum": 1}}},
    ]
    result = list(db.grades.aggregate(pipeline))
    return result[0] if result else None


def list_groups():
    db = get_db()
    return list(db.groups.find().sort("_id", 1))


def list_courses():
    db = get_db()
    return list(db.courses.find().sort("code", 1))


def list_teachers():
    db = get_db()
    return list(db.teachers.find().sort("lastName", 1))


def shard_status():
    db = get_db()
    return db.client.admin.command("serverStatus")


def shard_status_raw():
    db = get_db()
    config = db.client.config
    shards = list(config.shards.find())
    databases = list(config.databases.find())
    collections = list(config.collections.find())
    chunks = list(config.chunks.find().limit(20))
    return {
        "shards": shards,
        "databases": databases,
        "collections": collections,
        "chunks_sample": chunks,
    }
