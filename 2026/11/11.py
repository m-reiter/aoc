#!/usr/bin/python3

import fileinput

class Instruction:

  def __init__(self, line):

    instruction, *condition = line.split(" if ")

    if condition:

      condition = condition[0]
      acc, op, comp = condition.split()

      assert(acc == "acc")
      assert(op in "<>")
      comp = int(comp)

      self.comparison = comp

      self.condition = lambda acc: eval(condition)

    else:

      self.condition = lambda acc: True

      self.comparison = 0

    left, op, right = instruction.split(" = ")[1].split()

    if op == "+":
      
      self.operation = lambda acc: acc + int(right)

    elif op == "-":

      self.operation = lambda acc: int(left) - acc

    else:

      raise ValueError

  def execute(self, acc):
  
    if self.condition(acc):

      return self.operation(acc)

    else:

      return acc

class Computer:

  def __init__(self):
    
    self.program = [ Instruction(line.strip()) for line in fileinput.input() ]

    self.min_comparison = min(i.comparison for i in self.program)
    self.max_comparison = max(i.comparison for i in self.program)

  def run(self, input):
  
    acc = input

    for instruction in self.program:
    
      acc = instruction.execute(acc)

    return acc

  def find_twentysixes(self):
    
    twentysixes = []

    for seed in range(2 * self.min_comparison, 2 * self.max_comparison):

      if self.run(seed) == 2026:

        print(seed, self.max_comparison)

        twentysixes.append(seed)

    return twentysixes

def main():
  
  computer = Computer()

  # part 1
  print(computer.run(2026))

  # part 2
  print(computer.find_twentysixes())

if __name__ == "__main__":
  main()
