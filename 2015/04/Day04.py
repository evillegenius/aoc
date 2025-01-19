#!/usr/bin/env python3
"""
<Problem description here>
"""
from hashlib import md5
from itertools import count

class Day04:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day04')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

    def Part1(self):
        h = md5(self.contents.encode())
        for answer in count(1):
            h2 = h.copy()
            h2.update(b'%d' % answer)
            if h2.hexdigest().startswith('00000'):
                break

        return answer

    def Part2(self):
        h = md5(self.contents.encode())
        for answer in count(1):
            h2 = h.copy()
            h2.update(b'%d' % answer)
            if h2.hexdigest().startswith('000000'):
                break

        return answer

if __name__ == '__main__':
    problem = Day04()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
