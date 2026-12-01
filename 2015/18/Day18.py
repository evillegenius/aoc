#!/usr/bin/env python3
"""
<Problem description here>
"""

class Day18:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = set()

        self.steps = 100

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day18')
        parser.add_argument('-s', '--steps', type=int,
                            help='Number of steps to take')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        self.height = len(self.lines)
        self.width = len(self.lines[0])

        for row, line in enumerate(self.lines):
            for col, ch in enumerate(line):
                if ch == '#':
                    self.grid.add((row, col))

    def Part1(self):
        grid = self.grid
        for step in range(self.steps):
            newGrid = set()
            for row in range(self.height):
                for col in range(self.width):
                    neighbors = sum(1 if (row + dr, col + dc) in grid else 0
                                    for dr in (-1, 0, 1)
                                    for dc in (-1, 0, 1))
                    if (row, col) in grid:
                        if 3 <= neighbors <= 4:
                            newGrid.add((row, col))
                    elif neighbors == 3:
                        newGrid.add((row, col))
            grid = newGrid
    
        answer = len(grid)
        return answer

    def show(self, step, grid):
        print(f'Step {step}:')
        for row in range(self.height):
            line = ''.join('#' if (row, col) in grid else '.'
                           for col in range(self.width))
            print(line)
        print()

    def Part2(self):
        grid = self.grid
        grid.update([(0, 0),
                     (0, self.width - 1),
                     (self.height - 1, 0),
                     (self.height - 1, self.width - 1)])
        for step in range(self.steps):
            # self.show(step, grid)
            newGrid = set()
            for row in range(self.height):
                for col in range(self.width):
                    neighbors = sum(1 if (row + dr, col + dc) in grid else 0
                                    for dr in (-1, 0, 1)
                                    for dc in (-1, 0, 1))
                    if (row, col) in grid:
                        if 3 <= neighbors <= 4:
                            newGrid.add((row, col))
                    elif neighbors == 3:
                        newGrid.add((row, col))
            newGrid.update([(0, 0),
                            (0, self.width - 1),
                            (self.height - 1, 0),
                            (self.height - 1, self.width - 1)])
            grid = newGrid
        # self.show(self.steps, grid)
    
        answer = len(grid)
        return answer

if __name__ == '__main__':
    problem = Day18()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
