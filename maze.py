import random


class Maze:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

        self.grid = [
            ['#' for col in range(width)]
            for row in range(height)
        ]

        self.start = (1, 1)
        self.exit = None

        self.generate()

    def get_neighbors(self, row: int, col: int):
        neighbors = []

        directions = [
            (-2, 0),
            (2, 0),
            (0, -2),
            (0, 2)
        ]

        for direction_row, direction_col in directions:
            new_row = row + direction_row
            new_col = col + direction_col

            if (1 <= new_row < self.height - 1 and 1 <= new_col < self.width - 1
                    and self.grid[new_row][new_col] == '#'):

                neighbors.append((new_row, new_col))

        return neighbors

    def generate(self):
        stack = [self.start]

        start_row, start_col = self.start
        self.grid[start_row][start_col] = ' '

        while stack:
            row, col = stack[-1]

            neighbors = self.get_neighbors(row, col)

            if neighbors:
                new_row, new_col = random.choice(neighbors)

                wall_row = (row + new_row) // 2
                wall_col = (col + new_col) // 2

                self.grid[wall_row][wall_col] = ' '
                self.grid[new_row][new_col] = ' '

                stack.append((new_row, new_col))

            else:
                stack.pop()

        exit_cells = []

        for row in range(1, self.height - 1, 2):
            for col in range(1, self.width - 1, 2):
                if (row, col) != self.start:
                    exit_cells.append((row, col))

        self.exit = random.choice(exit_cells)

        self.grid[self.exit[0]][self.exit[1]] = 'E'

    def is_wall(self, row: int, col: int):
        return self.grid[row][col] == '#'

    def show(self, player):
        print('========== ЛАБИРИНТ ==========\n')

        for row in range(self.height):
            line = ''

            for col in range(self.width):
                if (row, col) == player:
                    line += 'P '
                elif (row, col) == self.exit:
                    line += 'E '
                elif self.grid[row][col] == '#':
                    line += '# '
                else:
                    line += '  '

            print(line)

        print('\nP - игрок')
        print('E - выход')
        print('# - стена')
