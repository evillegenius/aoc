#!/usr/bin/env python3
"""
<Problem description here>
"""
import re

class Day05:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day05')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

    def Part1(self):
        doublePat = re.compile(r'(.)\1')
        vowelPat = re.compile(r'[aeiou]')

        answer = 0
        for line in self.lines:
            if ('ab' not in line and
                'cd' not in line and
                'pq' not in line and
                'xy' not in line and
                doublePat.search(line) and
                len(vowelPat.findall(line)) >= 3):
                answer += 1 

        return answer

    def Part2(self):
        doublePat = re.compile(r'(..).*\1')
        vowelPat = re.compile(r'(.).\1')

        answer = 0
        for line in self.lines:
            if vowelPat.search(line) and doublePat.search(line):
                answer += 1 

        return answer


if __name__ == '__main__':
    problem = Day05()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
