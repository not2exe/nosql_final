from app import crud, display

MENU = """
╔══════════════════════════════════════════════╗
║         Университет — MongoDB CLI            ║
╠══════════════════════════════════════════════╣
║  1.  Список студентов                        ║
║  2.  Найти студента по ID                    ║
║  3.  Найти студентов по группе               ║
║  4.  Добавить студента                       ║
║  5.  Обновить статус студента                ║
║  6.  Удалить студента                        ║
║  7.  Оценки студента                         ║
║  8.  Добавить оценку                         ║
║  9.  Средний балл студента                   ║
║ 10.  Средний балл по группе                  ║
║ 11.  Средний балл по курсу                   ║
║ 12.  Список групп / курсов / преподавателей  ║
║ 13.  Статус шардинга                         ║
║  0.  Выход                                   ║
╚══════════════════════════════════════════════╝
"""


def main():
    while True:
        print(MENU)
        choice = input("Выберите действие: ").strip()

        try:
            if choice == "1":
                students = crud.list_students()
                display.show_students(students)

            elif choice == "2":
                sid = input("ID студента: ").strip()
                student = crud.find_student(sid)
                display.show_student(student)

            elif choice == "3":
                gid = input("ID группы: ").strip()
                students = crud.find_students_by_group(gid)
                display.show_students(students)

            elif choice == "4":
                sid = input("ID (номер студбилета): ").strip()
                last = input("Фамилия: ").strip()
                first = input("Имя: ").strip()
                middle = input("Отчество: ").strip()
                gid = input("ID группы: ").strip()
                year = int(input("Год поступления: ").strip())
                email = input("Email: ").strip()
                crud.add_student(sid, first, last, middle, gid, year, email)
                print("Студент добавлен.")

            elif choice == "5":
                sid = input("ID студента: ").strip()
                print("Статусы: active, graduated, expelled, academic_leave")
                status = input("Новый статус: ").strip()
                count = crud.update_student_status(sid, status)
                print(f"Обновлено записей: {count}")

            elif choice == "6":
                sid = input("ID студента: ").strip()
                confirm = input(f"Удалить студента {sid}? (y/n): ").strip()
                if confirm.lower() == "y":
                    count = crud.delete_student(sid)
                    print(f"Удалено записей: {count}")

            elif choice == "7":
                sid = input("ID студента: ").strip()
                grades = crud.get_student_grades(sid)
                display.show_grades(grades)

            elif choice == "8":
                sid = input("ID студента: ").strip()
                code = input("Код курса: ").strip()
                grade = int(input("Оценка (2-5): ").strip())
                sem = int(input("Семестр: ").strip())
                result = crud.add_grade(sid, code, grade, sem)
                if result:
                    print("Оценка добавлена.")
                else:
                    print("Ошибка: курс не найден.")

            elif choice == "9":
                sid = input("ID студента: ").strip()
                result = crud.avg_grade_student(sid)
                display.show_avg(result, f"Студент {sid}: ")

            elif choice == "10":
                gid = input("ID группы: ").strip()
                result = crud.avg_grade_by_group(gid)
                display.show_avg(result, f"Группа {gid}: ")

            elif choice == "11":
                code = input("Код курса: ").strip()
                result = crud.avg_grade_by_course(code)
                display.show_avg(result, f"Курс {code}: ")

            elif choice == "12":
                print("\n1 — Группы  2 — Курсы  3 — Преподаватели")
                sub = input("Выбор: ").strip()
                if sub == "1":
                    display.show_groups(crud.list_groups())
                elif sub == "2":
                    display.show_courses(crud.list_courses())
                elif sub == "3":
                    display.show_teachers(crud.list_teachers())

            elif choice == "13":
                info = crud.shard_status_raw()
                display.show_shard_status(info)

            elif choice == "0":
                print("Выход.")
                break

            else:
                print("Неверный выбор.")

        except Exception as e:
            print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
