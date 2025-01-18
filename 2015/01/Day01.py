#!/usr/bin/env python3
"""
<Problem description here>
"""
import sys
import re
import numpy as np

class Day01:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day01')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

    def Part1(self):
        answer = self.contents.count('(') - self.contents.count(')')
        return answer

    def Part2(self):
        floor = 0
        for i, move in enumerate(self.contents):
            if move == '(':
                floor += 1
            elif move == ')':
                floor -= 1
            if floor < 0:
                break
        else:
            return -1

        answer = i + 1
        return answer

if __name__ == '__main__':
    problem = Day01()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
