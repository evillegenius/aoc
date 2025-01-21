#!/usr/bin/env python3
"""
<Problem description here>
"""
import itertools

class Day11:
    def __init__(self):
        self.input = None

        self.contents = None
        # self.choices = list(range(ord('a'), ord('z') + 1))
        # self.choices.remove(ord('i'))
        # self.choices.remove(ord('l'))
        # self.choices.remove(ord('o'))

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day11')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip().encode()

    def RotChoices(self, start):
        "Rotate the set of choices around to start with start"
        rotPoint = self.choices.index(start)
        return self.choices[rotPoint:] + self.choices[:rotPoint]
        
    def PasswdGen(self, last):
        state = bytearray(last)
        while True:
            index = -1
            while state[index] == ord('z'):
                state[index] = ord('a')
                index -= 1
            if len(state) + index >= 0:
                state[index] += 1
                if state[index] in (ord('i'), ord('l'), ord('o')):
                    state[index] += 1
            yield state

    def Part1(self):
        print(f'starting password = {self.contents.decode()}')
        for passwd in self.PasswdGen(self.contents):
            nextDouble = -1
            doubles = triples = 0
            for i in (0, 1, 2, 3, 4, 5, 6):
                if i > nextDouble and passwd[i] == passwd[i + 1]:
                    nextDouble = i + 1
                    doubles += 1
                if i < 6 and passwd[i+1] == passwd[i] + 1 and passwd[i+2] == passwd[i] + 2:
                    triples += 1

                if doubles >= 2 and triples >= 1:
                    break
            else:
                continue

            if doubles >= 2 and triples >= 1:
                break
        
        self.answer1 = bytes(passwd)
        return self.answer1

    def Part2(self):
        print(f'starting password = {self.answer1.decode()}')
        for passwd in self.PasswdGen(self.answer1):
            nextDouble = -1
            doubles = triples = 0
            for i in (0, 1, 2, 3, 4, 5, 6):
                if i > nextDouble and passwd[i] == passwd[i + 1]:
                    nextDouble = i + 1
                    doubles += 1
                if i < 6 and passwd[i+1] == passwd[i] + 1 and passwd[i+2] == passwd[i] + 2:
                    triples += 1

                if doubles >= 2 and triples >= 1:
                    break
            else:
                continue

            if doubles >= 2 and triples >= 1:
                break
        
        self.answer2 = bytes(passwd)
        return self.answer2

if __name__ == '__main__':
    problem = Day11()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
