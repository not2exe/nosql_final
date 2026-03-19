from tabulate import tabulate


def show_students(students):
    if not students:
        print("Студенты не найдены.")
        return
    rows = []
    for s in students:
        rows.append([
            s["_id"],
            s.get("lastName", ""),
            s.get("firstName", ""),
            s.get("middleName", ""),
            s.get("groupId", ""),
            s.get("enrollmentYear", ""),
            s.get("status", ""),
        ])
    print(tabulate(rows,
                   headers=["ID", "Фамилия", "Имя", "Отчество", "Группа", "Год", "Статус"],
                   tablefmt="grid"))


def show_student(student):
    if not student:
        print("Студент не найден.")
        return
    rows = [
        ["ID", student["_id"]],
        ["Фамилия", student.get("lastName", "")],
        ["Имя", student.get("firstName", "")],
        ["Отчество", student.get("middleName", "")],
        ["Группа", student.get("groupId", "")],
        ["Год поступления", student.get("enrollmentYear", "")],
        ["Email", student.get("email", "")],
        ["Статус", student.get("status", "")],
    ]
    print(tabulate(rows, tablefmt="grid"))


def show_grades(grades):
    if not grades:
        print("Оценки не найдены.")
        return
    rows = []
    for g in grades:
        rows.append([
            g.get("courseCode", ""),
            g.get("courseName", ""),
            g.get("grade", ""),
            g.get("semester", ""),
            str(g.get("date", ""))[:10],
        ])
    print(tabulate(rows,
                   headers=["Код курса", "Название", "Оценка", "Семестр", "Дата"],
                   tablefmt="grid"))


def show_avg(result, label=""):
    if not result:
        print("Данные не найдены.")
        return
    print(f"{label}Средний балл: {result['avg']:.2f} (оценок: {result['count']})")


def show_groups(groups):
    if not groups:
        print("Группы не найдены.")
        return
    rows = [[g["_id"], g.get("name", ""), g.get("department", ""), g.get("course", "")] for g in groups]
    print(tabulate(rows, headers=["ID", "Название", "Факультет", "Курс"], tablefmt="grid"))


def show_courses(courses):
    if not courses:
        print("Курсы не найдены.")
        return
    rows = [[c.get("code", ""), c.get("name", ""), c.get("department", ""),
             c.get("credits", ""), c.get("semester", "")] for c in courses]
    print(tabulate(rows, headers=["Код", "Название", "Кафедра", "Кредиты", "Семестр"], tablefmt="grid"))


def show_teachers(teachers):
    if not teachers:
        print("Преподаватели не найдены.")
        return
    rows = [[t.get("lastName", ""), t.get("firstName", ""), t.get("middleName", ""),
             t.get("department", ""), t.get("position", "")] for t in teachers]
    print(tabulate(rows, headers=["Фамилия", "Имя", "Отчество", "Кафедра", "Должность"], tablefmt="grid"))


def show_shard_status(info):
    print("\n=== Шарды ===")
    for s in info.get("shards", []):
        print(f"  {s['_id']}: {s.get('host', '')}")

    print("\n=== Базы данных ===")
    for d in info.get("databases", []):
        print(f"  {d['_id']}: partitioned={d.get('partitioned', False)}")

    print("\n=== Шардированные коллекции ===")
    for c in info.get("collections", []):
        if c.get("key"):
            print(f"  {c['_id']}: key={c.get('key', {})}")

    print(f"\n=== Чанки (первые 20) ===")
    for ch in info.get("chunks_sample", []):
        print(f"  shard={ch.get('shard', '')}, ns={ch.get('ns', '')}, "
              f"min={ch.get('min', {})}, max={ch.get('max', {})}")
