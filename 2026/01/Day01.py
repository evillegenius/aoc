#!/usr/bin/env python3
"""
<Problem description here>
"""
from collections import Counter
from math import prod

class Day01:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []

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

        self.lines = self.contents.split('\n')

    def Part1(self):
        most_common = Counter(self.lines).most_common(3)
        ids = [int(item[0]) for item in most_common]
        answer = prod(ids)
        return answer

    def Part2(self):
        most_common = Counter(self.lines).most_common()
        ids = [int(item[0]) for item in most_common[-3:]]
        answer = prod(ids)
        return answer

if __name__ == '__main__':
    problem = Day01()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
