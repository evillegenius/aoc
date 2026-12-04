#!/usr/bin/env python3
"""
<Problem description here>
"""

#######################################################################
"""
P and V (point and vector) classes intended to be used with numpy grids. As such
the origin is in the upper left corner, coordinates are (row, col), and row increases
downward.
"""
import math
from typing import NamedTuple

class P(NamedTuple):
    """
    Point in a numpy grid.
    """
    row: 'int'
    col: 'int'

    def __add__(self, v: 'V'):
        return P(self.row + v.dr, self.col + v.dc)

    def __sub__(self, rhs: 'P|V'):
        if isinstance(rhs, P):
            return V(self.row - rhs.row, self.col - rhs.col)
        else:
            return P(self.row - rhs.dr, self.col - rhs.dc)

    def __mod__(self, v: 'V'):
        """Modulo operator, good for wrapping around into bounds"""
        return P(self.row % v.dr, self.col % v.dc)

    def __str__(self):
        return f'P({self.row}, {self.col})'

class V(NamedTuple):
    """
    A vector in a numpy grid.
    """
    dr: 'int'
    dc: 'int'

    def __add__(self, rhs: 'V|P'):
        if isinstance(rhs, P):
            return P(self.dr + rhs.row, self.dc + rhs.col)
        else:
            return V(self.dr + rhs.dr, self.dc + rhs.dc)

    def __sub__(self, v: 'V'):
        return V(self.dr - v.rd, self.dc - v.dc)

    def __mul__(self, rhs: 'int|V'):
        """Scalar multiplication or dot product"""
        if isinstance(rhs, 'V'):
            return self.dr * rhs.dr + self.dy * rhs.dy

        return V(self.dr * rhs, self.dc * rhs)

    def __rmul__(self, lhs: 'int'):
        return V(lhs * self.dr, lhs * self.dc)

    def __floordiv__(self, x: int):
        return V(self.dr // x, self.dr // x)

    def __neg__(self):
        return V(-self.dy, -self.dx)

    def __xor__(self, v: 'V'):
        """Cross product"""
        return self.dr * v.dr + self.dc * v.dc

    def __abs__(self):
        """Return the vector's magnitude or length"""
        return math.sqrt(self.dr * self.dr + self.dc * self.dc)

    def Right(self):
        return V(self.dc, -self.dr)

    def Left(self):
        return V(-self.dc, self.dr)

UP = V(-1, 0)
DOWN = V(1, 0)
LEFT = V(0, -1)
RIGHT = V(0, 1)

NORTH = UP
SOUTH = DOWN
EAST = RIGHT
WEST = LEFT

DIRECTIONS = (RIGHT, UP, LEFT, DOWN)

#######################################################################

import sys

class Day03:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse
        print(f'{sys.argv = }')

        parser = argparse.ArgumentParser('Day03')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        ########################################################################
        # If the puzzle is not grid/map based, delete these lines.
        gridKey = {'.': 0, '#': 1, 'O': 2}
        self.height = len(self.lines)
        self.width = len(self.lines[0])

        self.grid = set()
        for row, line in enumerate(self.lines):
            for col, ch in enumerate(line):
                if ch == '#':
                    self.grid.add(P(row, col))
        #
        ########################################################################


    def Part1(self):
        answer = 0
        largest = min(self.width, self.height)
        for side in range(1,largest):
            for corner in self.grid:
                x, y = corner
                if x + side < self.width and y + side < self.height:
                    if (P(x+side, y) in self.grid and
                        P(x, y+side) in self.grid and
                        P(x+side, y+side) in self.grid):
                        answer += 1
        return answer

    def Part2(self):
        answer = 0
        largest = min(self.width, self.height)
        for deltax in range(1, largest):
            for deltay in range(largest):
                d1 = V(deltax, deltay)
                d2 = V(deltax - deltay, deltay + deltax)
                d3 = V(-deltay, deltax)
                for corner in self.grid:
                    if ((corner + d1) in self.grid and
                        (corner + d2) in self.grid and
                        (corner + d3) in self.grid):
                        answer += 1
        return answer

if __name__ == '__main__':
    problem = Day03()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
