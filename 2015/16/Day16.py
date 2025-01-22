#!/usr/bin/env python3
"""
<Problem description here>
"""
import re

class Day16:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.sues = {}

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day16')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        for line in self.lines:
            sue, _, items = line.partition(': ')
            items = items.split(', ')
            itemDict = {}
            for item in items:
                name, _, value = item.partition(': ')
                itemDict[name] = int(value)
            self.sues[sue] = itemDict

        self.match = dict(children    = 3,
                          cats        = 7,
                          samoyeds    = 2,
                          pomeranians = 3,
                          akitas      = 0,
                          vizslas     = 0,
                          goldfish    = 5,
                          trees       = 3,
                          cars        = 2,
                          perfumes    = 1)

    def Part1(self):
        
        for sue, itemDict in self.sues.items():
            for k, v in itemDict.items():
                if self.match[k] != v: break
            else:
                answer = sue
                break

        return answer

    def Part2(self):
        for sue, itemDict in self.sues.items():
            for k, v in itemDict.items():
                if k in ('cats', 'trees'):
                    if self.match[k] >= v: break
                elif k in ('pomeranians', 'goldfish'):
                    if self.match[k] <= v: break
                else:
                    if self.match[k] != v: break
            else:
                answer = sue
                break

        return answer

if __name__ == '__main__':
    problem = Day16()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
