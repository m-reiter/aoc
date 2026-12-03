#!/usr/bin/python3

import fileinput

class Forest:

  def __init__(self):
    self.trees = []

    for row, line in enumerate(fileinput.input()):
      for column, symbol in enumerate(line.strip()):
        if symbol == "#":
          self.trees.append((row, column))

  def count_squares(self):

    count = 0

    for n,(row,column1) in enumerate(self.trees[:-3]):
      for _,column2 in [ t for t in self.trees[n+1:] if t[0] == row ]:
        side = column2 - column1
        if (row+side, column1) in self.trees and (row+side, column2) in self.trees:
          count += 1

    return count

def main():

  forest = Forest()

  # part 1
  print(forest.count_squares())

  # part 2

if __name__ == "__main__":
  main()
