from maze import Maze
from controls import Controls
from menu import Menu


class Game:
    def __init__(self):
        self.controls = Controls()
        self.menu = Menu(self.controls)

        self.player = (1, 1)

        self.maze_width = 15
        self.maze_height = 9

        self.maze = None
        self.completed = False

    def create_maze(self):
        self.maze = Maze(self.maze_width, self.maze_height)
        self.player = self.maze.start

    def move_player(self, key: str):
        directions = {
            self.controls.keys['Up']: (-1, 0),
            self.controls.keys['Down']: (1, 0),
            self.controls.keys['Left']: (0, -1),
            self.controls.keys['Right']: (0, 1)
        }

        if key not in directions:
            return

        direction_row, direction_col = directions[key]

        row, col = self.player

        new_row = row + direction_row
        new_col = col + direction_col

        if not self.maze.is_wall(new_row, new_col):
            self.player = (new_row, new_col)

    def play_game(self):
        self.create_maze()
        in_game = True

        while in_game:
            self.menu.clear_screen()
            self.maze.show(self.player)

            print('\nНайдите выход из лабиринта.')
            self.controls.show_controls()

            key = input('\nВаш ход: ').strip().upper()

            if key == 'X':
                in_game = False
            else:
                self.move_player(key)

                if self.player == self.maze.exit:
                    self.completed = True
                    self.menu.clear_screen()

                    print('/' * 30)
                    print('       ПОБЕДА!')
                    print('/' * 30)
                    print('\nНайден выход из лабиринта.')

                    input('\nНажмите Enter, чтобы вернуться в меню.')
                    in_game = False

    def run(self):
        running = True

        while running:
            choice = self.menu.show_menu()

            match choice:
                case '1':
                    self.play_game()
                case '2':
                    self.menu.show_progress(self.completed)
                case '3':
                    self.menu.show_controls_settings()
                case '4':
                    self.maze_width, self.maze_height = (self.menu.show_size_settings(self.maze_width,self.maze_height))
                case '5':
                    self.menu.clear_screen()
                    print('Выход из игры.')
                    running = False