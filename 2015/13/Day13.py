#!/usr/bin/env python3
"""
<Problem description here>
"""
import re

class Day13:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.score = {}
        self.names = set()

        self.linePat = re.compile(r'^(\w+) would (gain|lose) (\d+) .* to (\w+)\.$')

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day13')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        for line in self.lines:
            if match := self.linePat.match(line):
                name1, gainLose, amount, name2 = match.groups()
            else:
                assert False, f'No pattern match for {line=}'

            happiness = int(amount) * (1 if gainLose == 'gain' else -1)
            self.score[(name1, name2)] = happiness

            self.names.add(name1)
            self.names.add(name2)

        for (name1, name2), happiness in self.score.items():
            if name1 < name2:
                otherHappiness = self.score[(name2, name1)]
                self.score[(name1, name2)] += otherHappiness
                self.score[(name2, name1)] += happiness

    def Part1(self):
        import itertools
        answer = -999999999
        seats = len(self.names)
        for order in itertools.permutations(self.names):
            happiness = sum(self.score[(order[i], order[i-1])] for i in range(seats))
            answer = max(answer, happiness)

        return answer

    def Part2(self):
        import itertools
        for name in self.names:
            self.score[(name, 'me')] = 0
            self.score[('me', name)] = 0

        self.names.add('me')

        answer = -999999999
        seats = len(self.names)
        for order in itertools.permutations(self.names):
            happiness = sum(self.score[(order[i], order[i-1])] for i in range(seats))
            answer = max(answer, happiness)

        return answer

if __name__ == '__main__':
    problem = Day13()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
