#!/usr/bin/env python3
"""
<Problem description here>
"""
import sys
import re
import numpy as np

class Day02:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day02')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        self.packages = tuple(tuple(map(int, line.split('x'))) for line in self.lines)

    def Part1(self):
        answer = 0
        for l, w, d in self.packages:
            a, b, c = l * w, l * d, w * d
            answer += 2 * (a + b + c) + min(a, b, c)
        return answer

    def Part2(self):
        answer = 0
        for l, w, d in self.packages:
            p1, p2, p3 = 2 * (l + w), 2 * (l + d), 2 * (w + d)
            v = l * w * d
            answer += min(p1, p2, p3) + v
        return answer

if __name__ == '__main__':
    problem = Day02()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
