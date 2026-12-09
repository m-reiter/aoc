#!/usr/bin/python3

import fileinput

from P import P

TOP = P(-1, 0)
BOTTOM = P(1, 0)
LEFT = P(0, -1)
RIGHT = P(0, 1)

BLOCKS = {
  '#': { TOP, BOTTOM, LEFT, RIGHT },
  '.': set(),
  '|': { LEFT, RIGHT },
  '-': { TOP, BOTTOM },
  'F': { TOP, LEFT },
  '7': { TOP, RIGHT },
  'L': { BOTTOM, LEFT },
  'J': { BOTTOM, RIGHT }
}

CONNECTIONS = {
  '#': set(),
  '.': set(),
  '|': { TOP, BOTTOM },
  '-': { LEFT, RIGHT },
  'F': { BOTTOM, RIGHT },
  '7': { BOTTOM, LEFT },
  'L': { TOP, RIGHT },
  'J': { TOP, LEFT }
}

class Tile:

  def __init__(self, tile, row, column):
    self.symbol = tile
    self.position = P(row, column)
    self.position_factor = 1 + row + 1000 * column
    self.blocks = BLOCKS[tile]
    self.connections = CONNECTIONS[tile]

  def __repr__(self):
    return f'Tile("{self.symbol}", {self.position[0]}, {self.position[1]}) <{len(self.connections)} connections, {len(self.blocks)} blocks>'

  def __str__(self):
    return self.symbol

class Board:

  def __init__(self):
    
    self.tiles = dict()

    for row, line in enumerate(fileinput.input()):
      for column, tile in enumerate(line.strip()):
        self.tiles[P(row, column)] = Tile(tile, row, column)

    self.rows = row + 1
    self.columns = column + 1

    for row in range(-1, self.rows + 1):
      self.tiles[P(row, -1)] = Tile("#", 0, 0)
      self.tiles[P(row, self.columns)] = Tile("#", 0, 0)
      #self.tiles[P(row, 0)].blocks.add(LEFT)
      #self.tiles[P(row, self.columns - 1)].add(RIGHT)

    for column in range(self.columns):
      self.tiles[P(-1, column)] = Tile("#", 0, 0)
      self.tiles[P(self.rows, column)] = Tile("#", 0, 0)
      #self.tiles[P(0, column)].blocks.add(TOP)
      #self.tiles[P(self.rows - 1, column)}.blocks.add(BOTTOM)

  def __str__(self):
  
    return "\n".join(
      "".join(
        str(self.tiles[P(row, column)]) for column in range(self.columns)
      ) for row in range(self.rows)
    )

def main():
  pass

if __name__ == "__main__":
  main()
