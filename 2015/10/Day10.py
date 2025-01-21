#!/usr/bin/env python3
"""
<Problem description here>
"""
import re
import functools

class Day10:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

        self.repeatPat = re.compile(r'((\d)\2*)')

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day10')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)

    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

    def Recurse(self, text, depth):
        print(f'{40 - depth:3}: {len(text):12}')
        if depth == 0:
            return len(text)
        
        # Finall returns a list of tuples like ('111', '1')
        repeats = self.repeatPat.findall(text)
        newText = ''.join(str(len(item[0])) + item[1] for item in repeats)
        return self.Recurse(newText, depth - 1)

    def Part1(self):
        answer = self.Recurse(self.contents, depth=40)
        return answer

    def Part2(self):
        answer = self.Recurse(self.contents, depth=50)
        return answer

if __name__ == '__main__':
    problem = Day10()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
