#!/usr/bin/env python3
"""
<Problem description here>
"""
from collections import namedtuple
import functools

class Day07:
    Gate = namedtuple('Gate', 'name op input1 input2', defaults=[None])
        
    def __init__(self):
        self.input = None

        self.contents = None
        self.lines = []
        self.gates = {}

        self.ParseArgs()
        self.ParseInput()

    def ParseArgs(self, args=None):
        import argparse

        parser = argparse.ArgumentParser('Day07')
        parser.add_argument('input', nargs='?', default='input')

        parser.parse_args(args, self)

    def ParseInput(self):
        with open(self.input) as input:
            self.contents = input.read().strip()

        self.lines = self.contents.split('\n')

        for line in self.lines:
            expr, arrow, dest = line.partition(' -> ')
            assert dest not in self.gates
            tokens = expr.split()
            # a -> b
            # NOT a -> b
            # a AND b -> c
            # a OR b -> c
            # a LSHIFT b -> c
            # a RSHIFT b -> c
            if len(tokens) == 1:
                gate = self.Gate(dest, 'ASSIGN', tokens[0])
            elif len(tokens) == 2:
                gate = self.Gate(dest, 'NOT', tokens[1])
            elif len(tokens) == 3:
                gate = self.Gate(dest, tokens[1], tokens[0], tokens[2])

            self.gates[dest] = gate

    def Part1(self):
        @functools.cache
        def _eval(name):
            if name.isdigit():
                return int(name)

            gate = self.gates[name]
            op1 = _eval(gate.input1)
            op2 = _eval(gate.input2) if gate.input2 else None

            if gate.op == 'ASSIGN':
                return op1
            elif gate.op == 'NOT':
                return ~op1
            elif gate.op == 'AND':
                return op1 & op2
            elif gate.op == 'OR':
                return op1 | op2
            elif gate.op == 'LSHIFT':
                return (op1 << op2) & 0xFFFF
            elif gate.op == 'RSHIFT':
                return op1 >> op2
            else:
                assert gate.op in ('ASSIGN', 'NOT', 'AND', 'OR', 'LSHIFT', 'RSHIFT')

        answer = _eval('a')

        return answer

    def Part2(self):
        @functools.cache
        def _eval(name):
            if name.isdigit():
                return int(name)

            gate = self.gates[name]
            op1 = _eval(gate.input1)
            op2 = _eval(gate.input2) if gate.input2 else None

            if gate.op == 'ASSIGN':
                return op1
            elif gate.op == 'NOT':
                return ~op1
            elif gate.op == 'AND':
                return op1 & op2
            elif gate.op == 'OR':
                return op1 | op2
            elif gate.op == 'LSHIFT':
                return (op1 << op2) & 0xFFFF
            elif gate.op == 'RSHIFT':
                return op1 >> op2
            else:
                assert gate.op in ('ASSIGN', 'NOT', 'AND', 'OR', 'LSHIFT', 'RSHIFT')

        a = _eval('a')
        self.gates['b'] = self.Gate('b', 'ASSIGN', str(a))
        _eval.cache_clear()

        answer = _eval('a')

        return answer

if __name__ == '__main__':
    problem = Day07()

    answer1 = problem.Part1()
    print(f'Answer 1: {answer1}')

    answer2 = problem.Part2()
    print(f'Answer 2: {answer2}')
