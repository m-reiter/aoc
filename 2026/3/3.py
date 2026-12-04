#!/usr/bin/python3

import fileinput

class Forest:

  def __init__(self):
    self.trees = []

    for row, line in enumerate(fileinput.input()):
      for column, symbol in enumerate(line.strip()):
        if symbol == "#":
          self.trees.append((row, column))

    self.rows = row + 1
    self.columns = column + 1

  def __repr__(self):
    return f"<{self.columns}x{self.rows} forest with {len(self.trees)} trees>"

  def __str__(self):
    
    return "\n".join(
      "".join(
        [ "#" if (row,column) in self.trees else "." for column in range(self.columns) ]
      ) for row in range(self.rows)
    )

  def count__squares(self, angled=False):

    count = 0

    for n,(row1,column1) in enumerate(self.trees[:-3]):
      for row2,column2 in [ t for t in self.trees[n+1:] ]:
        dr = row2 - row1
        dc = column2 -column1
        if (dr == 0 or (angled and dr > 0)) and dc >0 and (row1+dc, column1-dr) in self.trees and (row2+dc, column2-dr) in self.trees:
          count += 1

    return count

def main():

  forest = Forest()

  # part 1
  print(forest.count_squares())

  # part 2
  print(forest.count__squares(angled = True))

if __name__ == "__main__":
  main()
