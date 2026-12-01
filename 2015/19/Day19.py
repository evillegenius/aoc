#!/usr/bin/env python3
"""
<Problem description here>
"""
import re
from math import inf
import functools

class Day19:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.replacements = []

        self.replPat = re.compile(r'(\w+) => (\w+)$')
        self.molecule = None

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day19')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        for line in self.lines:
            if match := self.replPat.match(line):
                self.replacements.append(match.groups())
            elif line:
                self.molecule = line

    def Part1(self):
        molecules = set()
        patternReps = {}
        for pat, rep in self.replacements:
            patternReps.setdefault(re.compile(pat), []).append(rep)

        for pattern, reps in patternReps.items():
            for match in pattern.finditer(self.molecule):
                for rep in reps:
                    molecules.add(self.molecule[:match.start()] +
                                  rep + 
                                  self.molecule[match.end():])
        answer = len(molecules)
        return answer

    def Part2(self):
        # Reverse the pattern and reps and see how fast we can get to 'e'
        precursors = {}
        for src, dst in self.replacements:
            precursors.setdefault(re.compile(dst), []).append(src)

        # Sort them by shortest to longest so we'll try the patterns that make
        # the output shorter first.
        for srcs in precursors.values():
            srcs.sort(key=len)

        precursors = [(k, v) for k, v in precursors.items()]

        bestSoFar = inf
        depth = 0

        @functools.cache
        def recurse(molecule):
            nonlocal depth, bestSoFar
            
            if molecule == 'e':
                bestSoFar = min(bestSoFar, depth)
                return bestSoFar

            depth += 1
            if depth >= bestSoFar:
                return
            
            for dst, srcs in precursors:
                for match in dst.finditer(molecule):
                    for src in srcs:
                        m = molecule[:match.start()] + src + molecule[match.end():]
                        if result := recurse(m):
                            return result

            depth -= 1
            return

        recurse(self.molecule)
        answer = bestSoFar
        return answer

if __name__ == '__main__':
    problem = Day19()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
