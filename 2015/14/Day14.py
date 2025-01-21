#!/usr/bin/env python3
"""
<Problem description here>
"""
import re
from collections import namedtuple

Stats = namedtuple('Stats', 'speed, duration, rest')

class Day14:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.deer = {}

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day14')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        parsePat = re.compile(r'(\w+) can fly (\d+) km/s for (\d+) .* rest for (\d+)')
        for line in self.lines:
            if match := parsePat.match(line):
                name, speed, duration, rest = match.groups()
            else:
                assert False, f'{line=} failed to match the pattern'

            speed, duration, rest = int(speed), int(duration), int(rest)
            self.deer[name] = Stats(speed, duration, rest)

    def Distance(self, stats, time):
        cycleLength = stats[1] + stats[2]
        cycles, secs = divmod(time, cycleLength)
        return stats[0] * stats[1] * cycles + stats[0] * min(secs, stats[1])
    
    def Part1(self):
        raceLen = 2503
        distances = [self.Distance(stats, raceLen) for stats in self.deer.values()]
        answer = max(distances)
        return answer

    def Part2(self):
        raceLen = 2503
        distances = dict.fromkeys(self.deer, 0)
        scores = dict.fromkeys(self.deer, 0)
        for time in range(1, raceLen + 1):
            for name, stats in self.deer.items():
                distances[name] = self.Distance(stats, time)
            maxDist = max(distances.values())
            for name, dist in distances.items():
                if dist == maxDist:
                    scores[name] += 1
        
        answer = max(scores.values())
        return answer

if __name__ == '__main__':
    problem = Day14()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
