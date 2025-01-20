#!/usr/bin/env python3
"""
<Problem description here>
"""
import re
import itertools

class Day09:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.grid = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day09')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        locs = set()
        self.distances = {}

        for line in self.lines:
            loc1, _, loc2, _, dist = line.split()
            locs.add(loc1)
            locs.add(loc2)
            self.distances[(loc1, loc2)] = int(dist)
            self.distances[(loc2, loc1)] = int(dist)

        self.locations = sorted(locs)

    def Part1(self):
        answer = sum(self.distances.values())
        for route in itertools.permutations(self.locations):
            dist = sum(self.distances[(route[i], route[i+1])] for i in range(len(route) - 1))
            answer = min(answer, dist)

        return answer

    def Part2(self):
        answer = 0
        for route in itertools.permutations(self.locations):
            dist = sum(self.distances[(route[i], route[i+1])] for i in range(len(route) - 1))
            answer = max(answer, dist)

        return answer

if __name__ == '__main__':
    problem = Day09()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
