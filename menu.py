from task7 import Task7

class MainMenu:
    def __init__(self):
        self.task7 = Task7()
        self.current_task = None
    
    def show_main_menu(self):
        """
        Показывает главное меню
        """
        print("\n" + "="*50)
        print("ГЛАВНОЕ МЕНЮ ПРОГРАММЫ")
        print("="*50)
        print("1. Выбрать задание №7")
        print("2. Завершить работу")
    
    def run(self):
        
        """
        Запускает главное меню
        """
        while True:
            self.show_main_menu()
            choice = input("\nВыберите действие (1-2): ").strip()
            
            if choice == "1":
                self.current_task = self.task7
                self.task7.run_menu()
            
            elif choice == "2":
                print("\nСпасибо за использование программы!")
                print("Программа завершена.")
                break
            
            else:
                print("Ошибка: выберите 1 или 2")