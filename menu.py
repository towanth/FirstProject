import os


class Menu:
    def __init__(self, controls):
        self.controls = controls

    def clear_screen(self):
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

    def show_menu(self):
        self.clear_screen()

        print('/' * 30)
        print('       ИГРА «ЛАБИРИНТ»')
        print('/' * 30)

        print('\n1. Начать игру')
        print('2. Мой прогресс')
        print('3. Управление')
        print('4. Размер лабиринта')
        print('5. Выход')

        print('\n' + '-' * 35)

        choice = ''
        choice_valid = False

        while not choice_valid:
            choice = input('\nВыберите действие: ')

            if choice in ('1', '2', '3', '4', '5'):
                choice_valid = True
            else:
                print('Неверный пункт меню. Введите 1, 2, 3, 4 или 5.')

        return choice

    def show_progress(self, completed: bool):
        in_progress = True

        while in_progress:
            self.clear_screen()

            print('----- ПРОГРЕСС -----\n')

            if completed:
                print('Лабиринт пройден.')
            else:
                print('Лабиринт не пройден.')

            print('\n1. Назад')

            choice = ''
            choice_valid = False

            while not choice_valid:
                choice = input('\nВыберите действие: ')

                if choice == '1':
                    choice_valid = True
                else:
                    print('Неверный пункт меню. Введите 1.')

            if choice == '1':
                in_progress = False

    def show_controls_settings(self):
        in_settings = True

        while in_settings:
            self.clear_screen()

            print('----- УПРАВЛЕНИЕ -----\n')
            self.controls.show_controls()

            print('\n1. Изменить клавишу')
            print('2. Назад')

            print('\n' + '-' * 35)

            choice = ''
            choice_valid = False

            while not choice_valid:
                choice = input('\nВыберите действие: ')

                if choice in ('1', '2'):
                    choice_valid = True
                else:
                    print('Неверный пункт меню. Введите 1 или 2.')

            if choice == '1':
                self.controls.change()

            elif choice == '2':
                in_settings = False

    def show_size_settings(self, current_width: int, current_height: int):
        maze_sizes = {
            '1': (15, 9),
            '2': (21, 13),
            '3': (31, 19)
        }

        in_settings = True

        while in_settings:
            self.clear_screen()

            print('----- РАЗМЕР ЛАБИРИНТА -----\n')
            print(f'Текущий размер: {current_width}x{current_height}')

            print('\n1. Изменить размер')
            print('2. Назад')

            print('\n' + '-' * 35)

            choice = ''
            choice_valid = False

            while not choice_valid:
                choice = input('\nВыберите действие: ')

                if choice in ('1', '2'):
                    choice_valid = True
                else:
                    print('Неверный пункт меню. Введите 1 или 2.')

            if choice == '1':
                print('\n1. Маленький: 15x9')
                print('2. Средний: 21x13')
                print('3. Большой: 31x19')

                choice_valid = False

                while not choice_valid:
                    choice = input('\nВыберите размер: ')

                    if choice in maze_sizes:
                        choice_valid = True
                    else:
                        print('Неверный выбор. Введите 1, 2 или 3.')

                current_width, current_height = maze_sizes[choice]

                print('\nРазмер лабиринта изменён.')

            elif choice == '2':
                in_settings = False

        return current_width, current_height
