#!/usr/bin/env python3
"""
<Problem description here>
"""
import collections

class Day17:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.sizes = []
        self.counts = collections.Counter()

        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day17')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')
        self.sizes = list(map(int, self.lines))
        self.sizes.sort()

    def Recurse(self, startInd, remSize, depth):
        count = 0
        if remSize == 0:
            self.counts.update([depth])
            return 1
        elif startInd >= len(self.sizes) or self.sizes[startInd] > remSize:
            return 0
        
        for i in range(startInd, len(self.sizes)):
            count += self.Recurse(i + 1, remSize - self.sizes[i], depth + 1)
        return count
    
    def Part1(self):
        answer = self.Recurse(0, 150, 0)
        return answer

    def Part2(self):
        minDepth = sorted(self.counts)[0]
        answer = self.counts[minDepth]
        return answer

if __name__ == '__main__':
    problem = Day17()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
