from bll.vector_service import VectorService

class Menu:
    def __init__(self):
        provider_type = input("Оберіть тип серіалізації (json/xml/binary/custom): ").strip().lower()
        self.service = VectorService(provider_type)

    def main_menu(self):
        while True:
            print("\n=== МЕНЮ ===")
            print("1. Додати вектор")
            print("2. Показати всі вектори")
            print("3. Збільшити всі вектори")
            print("4. Зменшити всі вектори")
            print("5. Зберегти у файл")
            print("6. Завантажити з файлу")
            print("7. Вихід")

            choice = input("Ваш вибір: ")

            if choice == "1":
                color = input("Колір: ")
                length = float(input("Довжина: "))
                angle = float(input("Кут: "))
                self.service.add_vector(color, length, angle)
                print("✅ Вектор додано.")
            elif choice == "2":
                for info in self.service.get_all():
                    print(info)
            elif choice == "3":
                times = float(input("На скільки разів збільшити: "))
                self.service.increase_all(times)
            elif choice == "4":
                times = float(input("На скільки разів зменшити: "))
                self.service.decrease_all(times)
            elif choice == "5":
                filename = input("Назва файлу для збереження: ")
                self.service.save(filename)
                print("💾 Дані збережено.")
            elif choice == "6":
                filename = input("Назва файлу для завантаження: ")
                self.service.load(filename)
                print("📂 Дані завантажено.")
            elif choice == "7":
                print("👋 Завершення роботи.")
                break
            else:
                print("❌ Невірний вибір!")
