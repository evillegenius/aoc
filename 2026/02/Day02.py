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


    def Part1(self, program=None):
        if program is None:
            program = self.contents
        waypoints = "roygbvroygbv"
        current = "r"
        index = 0
        answer = 0
        for waypoint in program:
            start = waypoints.find(current)
            dist = waypoints[start + 1:].index(waypoint) + 1
            print(f'{waypoint = }, {dist = }')
            answer += dist
            current = waypoint
        return answer

    def Part2(self):
        order = 'rvbgyo'
        program = ''.join(sorted(self.contents, key=lambda x: order.index(x)))
        print(f'{program = }')
        answer = self.Part1(program)
        return answer

    def Part2b(self):
        """Let's try this a completely different way..."""
        from collections import Counter
        program = Counter(self.contents)
        answer = ((program['r']) * 6 +
                  (program['v'] * 6 - 1) +
                  (program['b'] * 6 - 1) +
                  (program['g'] * 6 - 1) +
                  (program['y'] * 6 - 1) +
                  (program['o'] * 6 - 1))
        return answer

    def Part2c(self):
        """I'll bet I don't need collections.Counter at all"""
        program = self.contents
        answer = (program.count('r') * 6 +
                  program.count('v') * 6 - 1 +
                  program.count('b') * 6 - 1 +
                  program.count('g') * 6 - 1 +
                  program.count('y') * 6 - 1 +
                  program.count('o') * 6 - 1)
        return answer

if __name__ == '__main__':
    problem = Day02()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')

    answer2b = problem.Part2b()
    print(f'Answer 2b: {answer2b}')

    answer2c = problem.Part2c()
    print(f'Answer 2c: {answer2b}')
