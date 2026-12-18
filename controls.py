class Controls:
    def __init__(self):
        self.keys = {
            'Up': 'W',
            'Down': 'S',
            'Left': 'A',
            'Right': 'D'
        }

    def show_controls(self):
        print('Управление')
        print(f'Вверх:  {self.keys['Up']}')
        print(f'Вниз:   {self.keys['Down']}')
        print(f'Влево:  {self.keys['Left']}')
        print(f'Вправо: {self.keys['Right']}')
        print('X - вернуться в меню')

    def change(self):
        directions = {
            '1': 'Up',
            '2': 'Down',
            '3': 'Left',
            '4': 'Right'
        }

        names = {
            'Up': 'Вверх',
            'Down': 'Вниз',
            'Left': 'Влево',
            'Right': 'Вправо'
        }

        print('\nИзменение управления')
        print('Клавишу для какого действия хотите поменять?')
        print('1. Вверх')
        print('2. Вниз')
        print('3. Влево')
        print('4. Вправо')

        choice = ''
        choice_valid = False

        while not choice_valid:
            choice = input('\nВыберите действие: ').strip()

            if choice in directions:
                choice_valid = True
            else:
                print('Неверный выбор. Введите число от 1 до 4.')

        direction = directions[choice]

        changed = False
        key = ''

        while not changed:
            key = input(f'Введите новую клавишу для действия: {names[direction]}\n').strip().upper()

            if len(key) != 1:
                print('Необходимо ввести одну клавишу.')

            elif key == 'X':
                print('Клавишу X нельзя присвоить другому действию.')

            elif key in self.keys.values():
                print('Эта клавиша уже используется.')

            else:
                self.keys[direction] = key
                changed = True

        print(f'\nКлавиша для действия {names[direction]} изменена на {key}.')
