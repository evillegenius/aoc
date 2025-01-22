#!/usr/bin/env python3
"""
<Problem description here>
"""
import re
from collections import namedtuple
import math

class Ingredient(namedtuple('Ingredient', 'capacity, durability, flavor, texture, calories')):
    def __mul__(self, rhs):
        return Ingredient(self.capacity   * rhs,
                          self.durability * rhs,
                          self.flavor     * rhs,
                          self.texture    * rhs,
                          self.calories   * rhs)
    def __add__(self, rhs):
        return Ingredient(self.capacity   + rhs.capacity,
                          self.durability + rhs.durability,
                          self.flavor     + rhs.flavor,
                          self.texture    + rhs.texture,
                          self.calories   + rhs.calories)
    def Score1(self):
        if any(property <= 0 for property in self):
            return 0
        return math.prod(self[:4])

class Day15:
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.ingredients = {}

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day15')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)


    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        ingredientPat = re.compile(r'^(\w+):'
                                   r' capacity (-?\d+),'     
                                   r' durability (-?\d+),'
                                   r' flavor (-?\d+),'
                                   r' texture (-?\d+),'
                                   r' calories (-?\d+)')
        for line in self.lines:
            if match := ingredientPat.match(line):
                parts = match.groups()
                self.ingredients[parts[0]] = Ingredient(*map(int, parts[1:]))

    def Part1(self):
        answer = 0
        limit = 100
        names = list(self.ingredients)
        for a in range(limit + 1):
            ingA = self.ingredients[names[0]] * a
            for b in range(limit + 1 - a):
                ingB = self.ingredients[names[1]] * b
                for c in range(limit + 1 - a - b):
                    ingC = self.ingredients[names[2]] * c
                    d = limit - a - b - c
                    ingD = self.ingredients[names[3]] * d
                    recipe = ingA + ingB + ingC + ingD
                    score = recipe.Score1()
                    answer = max(answer, score)

        return answer

    def Part2(self):
        answer = 0
        limit = 100
        names = list(self.ingredients)
        for a in range(limit + 1):
            ingA = self.ingredients[names[0]] * a
            if ingA[4] > 500: break
            for b in range(limit + 1 - a):
                ingB = self.ingredients[names[1]] * b
                if ingA[4] + ingB[4] > 500: break
                for c in range(limit + 1 - a - b):
                    ingC = self.ingredients[names[2]] * c
                    d = limit - a - b - c
                    ingD = self.ingredients[names[3]] * d
                    if ingA[4] + ingB[4] + ingC[4] + ingD[4] > 500: break
                    recipe = ingA + ingB + ingC + ingD
                    score = recipe.Score1()
                    answer = max(answer, score)

        return answer

if __name__ == '__main__':
    problem = Day15()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
