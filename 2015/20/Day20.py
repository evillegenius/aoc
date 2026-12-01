#!/usr/bin/env python3
"""
<Problem description here>
"""
import math
import itertools

bestTotal = 0

class Day20:
    def __init__(self):
        self.input = None

        self.contents = None
        self.presents = 0

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day20')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)

    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.presents = int(self.contents)

    def Factor(self, n):
        factors = []
        if n % 2 == 0:
            count = 0
            while n % 2 == 0:
                count += 1
                n //= 2
            factors.append((2, count))

        f = 3
        while n >= f:
            if n % f == 0:
                count = 0
                while n % f == 0:
                    count += 1
                    n //= f
                factors.append((f, count))
            f += 2

        assert n == 1
        return factors
    
    def AllFactors(self, factors):
        terms = []
        for prime, count in factors:
            terms.append(tuple(prime ** i for i in range(count + 1)))

        return map(math.prod, itertools.product(*terms))

    def Part1(self):
        # The formula for the sum of all the proper factors is based on the
        # prime factorization. Given the prime factorization of a number is
        #     p1 ** e1 * p2 ** e1 + ... + pn ** en
        #
        # The the proper factors are all combinations of the available prime
        # numbers. That is
        #     (p1 ** 0 + p1 ** 1 + ... + p1 ** e1) *
        #     (p2 ** 0 + p2 ** 1 + ... + p2 ** e2) *
        #           ...
        #     (pn ** 0 + pn ** 1 + ... + pn ** en)
        #
        # Each of those terms is the sum of a geometric series so the formula
        # can be written as:
        #     (p1 ** (e1 + 1) - 1) / (p1 - 1) *
        #     (p2 ** (e2 + 1) - 1) / (p2 - 1) *
        #           ...
        #     (pn ** (en + 1) - 1) / (pn - 1) *
        #
        # We know what that product is. Try to find p1 ... pn and e1 ... en such
        # that the desired product is achieved. Then compose the number from the
        # prime factorization
        factorSum = self.presents / 10

        factorSumFactors = self.Factor(factorSum)
        targets = set(self.AllFactors(factorSumFactors))
        targets.remove(1)

        for target in targets:
            # Asume we have a p and number of terms c, the sum of the geometric
            # series (p ** 0 + p ** 1 + ... + p ** c) is
            #     sum = (p ** (c + 1) - 1) / (p - 1)

        answer = 1
        while self.SumOfFactors(answer) != factorSum:
            answer += 1

        return answer

    def Part2(self):
        answer = 0
        return answer

if __name__ == '__main__':
    problem = Day20()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
