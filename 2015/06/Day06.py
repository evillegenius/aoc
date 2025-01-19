#!/usr/bin/env python3
"""
<Problem description here>
"""
import re
import numpy as np

class Day06:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day06')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        linePat = re.compile(r'^(turn on|turn off|toggle) (\d+),(\d+) through (\d+),(\d+)$')
        self.instr = []
        for line in self.lines:
            if match := linePat.match(line):
                i, r1, c1, r2, c2 = match.groups()
                i = 1 if i == 'turn on' else (0 if i == 'turn off' else -1)
                r1, c1, r2, c2 = int(r1), int(c1), int(r2) + 1, int(c2) + 1
                self.instr.append((i, r1, r2, c1, c2))
            else:
                print(f'no match! {line = }')

    def Part1(self):
        grid = np.zeros((1000, 1000), dtype=np.int8)

        for i, r1, r2, c1, c2 in self. instr:
            if i == -1:
                grid[r1:r2,c1:c2] = 1 - grid[r1:r2,c1:c2]
            else:
                grid[r1:r2,c1:c2] = i

        answer = grid.sum()
        return answer

    def Part2(self):
        grid = np.zeros((1000, 1000), dtype=np.int16)

        for i, r1, r2, c1, c2 in self. instr:
            if i == -1:
                grid[r1:r2,c1:c2] += 2
            elif i == 0:
                grid[r1:r2,c1:c2] = np.maximum(grid[r1:r2,c1:c2] - 1, 0)
            else:
                grid[r1:r2,c1:c2] += i

        answer = grid.sum()
        return answer

if __name__ == '__main__':
    problem = Day06()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
