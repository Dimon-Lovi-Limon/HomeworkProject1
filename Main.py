import json
import os

# Это класс ученика
class Student:
    # Аналог конструктора для класса
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.grades = {}

# Добавляет оценку. Нет, если нет предмета
    def add_grade(self, subject, grade):
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

# Показывает оценки по имени и фамиили ученика. Если нет, то нет.
    def show_grades(self):
        print(f"\nОценки: {self.name} {self.surname}")
        if not self.grades:
            print("Оценок пока нет.")
            return
        for subject, grades in self.grades.items():
            print(f"{subject}: {grades}")

#Просто показывает средний балл по предметам
    def get_average(self):
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

# Получить сразу полное имя
    def get_full_name(self):
        return f"{self.name} {self.surname}"

# Это класс дневника. Здесь всё основное
class SchoolDiary:
    # Конструктор. Здесь начинаем получать json
    def __init__(self):
        self.students = []
        self.filename = "diary.json"

    # Добавить ученика
    def add_student(self, student):
        # Если ученик находится, то ничего.
        if self.find_student(
            student.name,
            student.surname
        ):
            print("Такой ученик уже существует!")
            return False

        self.students.append(student)
        print("Ученик добавлен!")
        self.save_to_json()
        return True

    # Показать всех учеников
    def show_students(self):
        print("\n===== СПИСОК УЧЕНИКОВ =====")
        if not self.students:
            print("Учеников пока нет.")
            return
        for index, student in enumerate(self.students, start=1):
            print(f"{index}. {student.get_full_name()}")

    # Найти ученика
    def find_student(self, name, surname):
        for student in self.students:
            if (
                student.name.lower() == name.lower()
                and student.surname.lower() == surname.lower()
            ):
                return student
        return None

    # Сохранение в JSON
    def save_to_json(self):
        data = {
            "students": []
        }

        for student in self.students:
            student_data = {
                "name": student.name,
                "surname": student.surname,
                "grades": student.grades
            }
            data["students"].append(student_data)

        try:
            with open(self.filename,"w", encoding="utf-8") as file:
                json.dump(data,file,ensure_ascii=False,indent=4)
            print("Дневник сохранён!")
        except OSError as error:
            print(f"Ошибка сохранения: {error}")

    # Загрузка из JSON
    def load_from_json(self):
        if not os.path.exists(self.filename):
            print("Файл дневника не найден. Создаём новый.")
            return
        try:
            with open(
                self.filename,
                "r",
                encoding="utf-8"
            ) as file:
                data = json.load(file)

            students = []

            for student_data in data["students"]:
                student = Student(
                    student_data["name"],
                    student_data["surname"]
                )

                student.grades = student_data["grades"]
                students.append(student)

            self.students = students

            print("Дневник успешно загружен!")

        except (json.JSONDecodeError, KeyError, TypeError) as error:
            print(f"Ошибка чтения дневника: {error}")

        except OSError as error:
            print(f"Ошибка открытия файла: {error}")

# Функции самого меню
def add_student_menu(diary):
    print("\n===== ДОБАВЛЕНИЕ УЧЕНИКА =====")
    name = input("Имя: ").strip()
    surname = input("Фамилия: ").strip()
    if not name or not surname:
        print("Имя и фамилия не могут быть пустыми!")
        return
    student = Student(name, surname)
    diary.add_student(student)

# Добавить оценку меню
def add_grade_menu(diary):
    print("\n===== ДОБАВЛЕНИЕ ОЦЕНКИ =====")
    name = input("Имя ученика: ").strip()
    surname = input("Фамилия ученика: ").strip()
    student = diary.find_student(name, surname)
    if student is None:
        print("Ученик не найден!")
        return
    subject = input("Предмет: ").strip()
    if not subject:
        print("Название предмета не может быть пустым!")
        return
    try:
        grade = int(input("Оценка (2-5): "))

        if grade < 2 or grade > 5:
            print("Оценка должна быть от 2 до 5!")
            return

    except ValueError:
        print("Нужно ввести целое число!")
        return

    student.add_grade(subject, grade)

    diary.save_to_json()


def show_grades_menu(diary):
    print("\n===== ПРОСМОТР ОЦЕНОК =====")

    name = input("Имя ученика: ").strip()
    surname = input("Фамилия ученика: ").strip()

    student = diary.find_student(name, surname)

    if student is None:
        print("Ученик не найден!")
        return

    student.show_grades()


def show_average_menu(diary):
    print("\n===== СРЕДНИЙ БАЛЛ =====")

    name = input("Имя ученика: ").strip()
    surname = input("Фамилия ученика: ").strip()

    student = diary.find_student(name, surname)

    if student is None:
        print("Ученик не найден!")
        return

    average = student.get_average()

    print(f"Средний балл: {average:.2f}")

# Главная часть программы
def main():
    # Создание дневника
    diary = SchoolDiary()

    # Загружаем данные при запуске
    diary.load_from_json()
    # Повторять всегда
    while True:
        print("\n" + "=" * 35)
        print("         ШКОЛЬНЫЙ ДНЕВНИК")
        print("=" * 35)
        # Выбрать вариант
        print("1. Добавить ученика")
        print("2. Показать учеников")
        print("3. Добавить оценку")
        print("4. Показать оценки ученика")
        print("5. Показать средний балл")
        print("6. Сохранить дневник")
        print("0. Выход")

        choice = input("\nВыберите действие: ").strip()

        if choice == "1":
            add_student_menu(diary)

        elif choice == "2":
            diary.show_students()

        elif choice == "3":
            add_grade_menu(diary)

        elif choice == "4":
            show_grades_menu(diary)

        elif choice == "5":
            show_average_menu(diary)

        elif choice == "6":
            diary.save_to_json()

        elif choice == "0":
            diary.save_to_json()
            print("До свидания!")
            break
        # Защита от дурака
        else:
            print("Неверный пункт меню!")
# Запуск программы
if __name__ == "__main__":
    main()
