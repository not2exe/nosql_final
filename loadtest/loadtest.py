import json
import random
import statistics
import time
from datetime import datetime

from bson import ObjectId
from pymongo import MongoClient

ITERATIONS = 500


def benchmark(func, iterations=ITERATIONS):
    latencies = []
    for _ in range(iterations):
        start = time.perf_counter()
        func()
        elapsed = time.perf_counter() - start
        latencies.append(elapsed * 1000)
    latencies.sort()
    return {
        "iterations": iterations,
        "min_ms": round(min(latencies), 3),
        "max_ms": round(max(latencies), 3),
        "mean_ms": round(statistics.mean(latencies), 3),
        "median_ms": round(statistics.median(latencies), 3),
        "p95_ms": round(latencies[int(len(latencies) * 0.95)], 3),
        "p99_ms": round(latencies[int(len(latencies) * 0.99)], 3),
        "ops_per_sec": round(iterations / (sum(latencies) / 1000), 2),
        "latencies": [round(l, 3) for l in latencies],
    }


def main():
    client = MongoClient("mongodb://localhost:27017/")
    db = client.university

    student_ids = [s["_id"] for s in db.students.find({}, {"_id": 1}).limit(1000)]
    group_ids = [g["_id"] for g in db.groups.find({}, {"_id": 1})]
    course_ids = [c["_id"] for c in db.courses.find({}, {"_id": 1})]
    teacher_ids = [t["_id"] for t in db.teachers.find({}, {"_id": 1})]

    if not student_ids or not course_ids or not teacher_ids:
        print("Ошибка: БД пуста. Сначала запустите generate_data.py.")
        return

    results = {}

    print("1/6 Single insert (grades)...")
    def single_insert():
        db.grades.insert_one({
            "studentId": random.choice(student_ids),
            "courseId": random.choice(course_ids),
            "teacherId": random.choice(teacher_ids),
            "grade": random.randint(2, 5),
            "date": datetime.now(),
            "semester": random.randint(1, 8),
        })
    results["single_insert"] = benchmark(single_insert)

    print("2/6 Bulk insert (1000 grades)...")
    def bulk_insert():
        docs = []
        for _ in range(1000):
            docs.append({
                "studentId": random.choice(student_ids),
                "courseId": random.choice(course_ids),
                "teacherId": random.choice(teacher_ids),
                "grade": random.randint(2, 5),
                "date": datetime.now(),
                "semester": random.randint(1, 8),
            })
        db.grades.insert_many(docs)
    results["bulk_insert_1000"] = benchmark(bulk_insert, iterations=50)

    print("3/6 Find by _id (students)...")
    def find_by_id():
        db.students.find_one({"_id": random.choice(student_ids)})
    results["find_by_id"] = benchmark(find_by_id)

    print("4/6 Find by studentId (grades)...")
    def find_by_student_id():
        list(db.grades.find({"studentId": random.choice(student_ids)}).limit(50))
    results["find_by_student_id"] = benchmark(find_by_student_id)

    print("5/6 Aggregation (avg grade)...")
    def aggregation():
        list(db.grades.aggregate([
            {"$match": {"studentId": random.choice(student_ids)}},
            {"$group": {"_id": None, "avg": {"$avg": "$grade"}}},
        ]))
    results["aggregation_avg"] = benchmark(aggregation)

    print("6/6 Range scan (students by group)...")
    def range_scan():
        list(db.students.find({"groupId": random.choice(group_ids)}))
    results["range_scan_group"] = benchmark(range_scan)

    results_summary = {}
    for name, data in results.items():
        results_summary[name] = {k: v for k, v in data.items() if k != "latencies"}

    with open("loadtest/results.json", "w") as f:
        json.dump(results, f, indent=2)

    print("\n" + "=" * 70)
    print(f"{'Операция':<25} {'Mean':>8} {'Median':>8} {'P95':>8} {'P99':>8} {'Ops/s':>10}")
    print("=" * 70)
    for name, data in results_summary.items():
        print(f"{name:<25} {data['mean_ms']:>7.2f}ms {data['median_ms']:>7.2f}ms "
              f"{data['p95_ms']:>7.2f}ms {data['p99_ms']:>7.2f}ms {data['ops_per_sec']:>9.1f}")
    print("=" * 70)
    print(f"\nРезультаты сохранены в loadtest/results.json")

    client.close()


if __name__ == "__main__":
    main()
