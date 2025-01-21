#!/usr/bin/env python3
"""
<Problem description here>
"""
import re

class Day12:
    def __init__(self):
        self.input = None

        self.contents = None

        self.numbersPat = re.compile(r'-?\d+')

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day12')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

    def Part1(self):
        answer = sum(map(int, self.numbersPat.findall(self.contents)))
        return answer

    def Traverse(self, data):
        total = 0
        if isinstance(data, dict):
            for value in data.values():
                if value == "red":
                    return 0
                elif isinstance(value, int):
                    total += value
                else:
                    total += self.Traverse(value)
        elif isinstance(data, (list, tuple)):
            for value in data:
                if isinstance(value, int):
                    total += value
                else:
                    total += self.Traverse(value)

        return total
                    
    def Part2(self):
        import json
        data = json.loads(self.contents)
        
        answer = self.Traverse(data)
        return answer

if __name__ == '__main__':
    problem = Day12()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
