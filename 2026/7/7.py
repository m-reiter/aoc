#!/usr/bin/python3

import fileinput

from P import P

def read_input():

  instructions = dict()
  coordinates = dict()

  for line in fileinput.input():
    location, description = line.strip().split(" is ")
    instructions[location] = description

  return instructions, coordinates

def resolve_location(location, instructions, coordinates):
  
  if (description := instructions[location]).startswith("at "):

    x,y = map(int, description.split(" ")[1].split(","))
    coordinates[location] = P(x,y)

  elif " from " in description:

    offset, reference = description.split(" from ")
    resolve_location(reference, instructions, coordinates)

    offset = P(*tuple(int(n) for n in offset.split(",")))

    coordinates[location] = coordinates[reference] + offset

  elif description.startswith("between"):

    references = description.split("between ")[1].split(" and ")

    for r in references:
      resolve_location(r, instructions, coordinates)

    middle = P(*map(int, .5 * sum(coordinates[r] for r in references)))
    coordinates[location] = middle

  return coordinates[location]

def main():
  instructions, coordinates = read_input()

  # part 1
  print(",".join(map(str, resolve_location("SHOVEL", instructions, coordinates))))

  # part 2
  print(",".join(map(str, resolve_location("RDJ", instructions, coordinates))))

if __name__ == "__main__":
  main()
