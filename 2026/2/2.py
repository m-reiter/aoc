#!/usr/bin/python3

import fileinput

WAYPOINTS = "roygbv"

def move(position, destination):
  return (destination - (position % len(WAYPOINTS) + 1)) % len(WAYPOINTS) + 1

def main():

  program = [ WAYPOINTS.index(c) for c in fileinput.input().readline().strip() ]

  # part 1
  position = 0
  for destination in program:
    position += move(position, destination)

  print(position)

  # part 2
  position = 0

  while program:
    destination = max(set(program), key = lambda x: move(position, x))
    position += move(position, destination)
    program.remove(destination)

  print(position)


if __name__ == "__main__":
  main()
