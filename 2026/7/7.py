#!/usr/bin/python3

import fileinput
import re

from P import P

# regular expressions for instruction types
AT = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
FROM = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)")
BETWEEN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

class Instruction:

  def __init__(self, line):
    self.line = line

    if match := AT.match(line):

      self.location, x, y = match.groups()
      self.position = P(int(x), int(y))
      self.resolve = self.resolve_at
    
    elif match := FROM.match(line):
    
      self.location, x, y, self.reference = match.groups()
      self.offset = P(int(x), int(y))
      self.resolve = self.resolve_from

    elif match := BETWEEN.match(line):
    
      self.location, *self.endpoints = match.groups()
      self.resolve = self.resolve_between

    else:

      raise ValueError

  def resolve_at(self, coordinates):

    coordinates[self.location] = self.position

    return True

  def resolve_from(self, coordinates):
    
    if self.reference in coordinates:
      
      coordinates[self.location] = coordinates[self.reference] + self.offset

      return True

    elif self.location in coordinates:

      coordinates[self.reference] = coordinates[self.location] - self.offset

      return True

    else:

      return False

  def resolve_between(self, coordinates):

    if all(l in coordinates for l in self.endpoints):

      fro, to = (coordinates[e] for e in self.endpoints)

      coordinates[self.location] = P(*map(int, 0.5 * (fro + to)))
      
      return True

    elif self.location in coordinates and any(l in coordinates for l in self.endpoints):

      unknown, anchor = sorted(self.endpoints, key = lambda x: x in coordinates)

      coordinates[unknown] = (a := coordinates[anchor]) + 2 * (coordinates[self.location] - a)

      return True

    else:
    
      return False

  def __repr__(self):
    return f'Instruction("{self.line}")'


def resolve_grid(instructions, coordinates):

  while instructions:

    remainder = []

    for i in instructions:
      if not i.resolve(coordinates):
        remainder.append(i)

    if instructions == remainder:
      print("no change")
      breakpoint()
      break

    instructions = remainder

def main():

  instructions = [ Instruction(line.strip()) for line in fileinput.input() ]

  coordinates = dict()
  resolve_grid(instructions, coordinates)

  # part 1
  print(",".join(map(str, coordinates["SHOVEL"])))

  # part 2
  print(",".join(map(str, coordinates["X"])))

if __name__ == "__main__":
  main()
