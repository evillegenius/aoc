#!/usr/bin/env python3
"""
<Problem description here>
"""
import sys
import re
import numpy as np

class Day08:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day08')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)

    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

    def Part1(self):
        answer = 0
        for line in self.lines:
            code = len(line)
            data = len(eval(line))
            answer += code - data
        return answer

    def Part2(self):
        answer = 0
        for line in self.lines:
            code = len(line)
            # add 2 for enclosing quotes
            encoded = 2 + len(line.replace('\\', '\\\\').replace('"', '\\"'))
            answer += encoded - code

        return answer

if __name__ == '__main__':
    problem = Day08()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
