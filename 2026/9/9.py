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

PRINT_TIMES = {
  '#': 0,
  '.': 0,
  '|': 2,
  '-': 3,
  'F': 5,
  '7': 7,
  'L': 11,
  'J': 13
}

class Tile:

  def __init__(self, tile, row, column):
    self.symbol = tile
    self.position = P(row, column)
    self.position_factor = 1 + row + 1000 * column
    self.blocks = BLOCKS[tile].copy()
    self.connections = CONNECTIONS[tile].copy()
    self.resolved = False

  def resolve(self):

    if self.resolved:
      return False
    elif len(self.blocks) == 2:
      for symbol, blocks in BLOCKS.items():
        if blocks == self.blocks:
          self.symbol = symbol
          self.connections = CONNECTIONS[symbol].copy()
          self.resolved = True
    elif len(self.connections) == 2:
      for symbol, connections in CONNECTIONS.items():
        if connections == self.connections:
          self.symbol = symbol
          self.blocks = BLOCKS[symbol].copy()
          self.resolved = True
    else:
      return False

    return True

  def __eq__(self, string):
    return self.symbol == string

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

    for row in range(-2, self.rows + 2):
      self.tiles[P(row, -2)] = Tile("#", 0, 0)
      self.tiles[P(row, -1)] = Tile("#", 0, 0)
      self.tiles[P(row, self.columns)] = Tile("#", 0, 0)
      self.tiles[P(row, self.columns + 1)] = Tile("#", 0, 0)
      #self.tiles[P(row, 0)].blocks.add(LEFT)
      #self.tiles[P(row, self.columns - 1)].add(RIGHT)

    for column in range(self.columns):
      self.tiles[P(-2, column)] = Tile("#", 0, 0)
      self.tiles[P(-1, column)] = Tile("#", 0, 0)
      self.tiles[P(self.rows, column)] = Tile("#", 0, 0)
      self.tiles[P(self.rows + 1, column)] = Tile("#", 0, 0)
      #self.tiles[P(0, column)].blocks.add(TOP)
      #self.tiles[P(self.rows - 1, column)}.blocks.add(BOTTOM)

    for row in range(-1, self.rows + 1):
      for column in range(-1, self.columns + 1):
        if (tile := self.tiles[pos := P(row, column)]) != ".":
          blocks = BLOCKS[tile.symbol]
          for block in blocks:
            self.tiles[pos + block].blocks.add(-1 * block)
          connections = CONNECTIONS[tile.symbol]
          for connection in connections:
            self.tiles[pos + connection].connections.add(-1 * connection)

  def resolve(self):

    while True:
      resolved = 0
      for row in range(self.rows):
        for column in range(self.columns):
          if (tile := self.tiles[pos := P(row, column)]).resolve():
            resolved += 1
            for block in tile.blocks:
              self.tiles[pos + block].blocks.add(-1 * block)
            for connection in tile.connections:
              self.tiles[pos + connection].connections.add(-1 * connection)
      if not resolved:
        break

  def print_time(self):
    return sum(PRINT_TIMES[tile.symbol] * tile.position_factor for tile in self.tiles.values())

  def __str__(self):
  
    return "\n".join(
      "".join(
        str(self.tiles[P(row, column)]) for column in range(self.columns)
      ) for row in range(self.rows)
    )

def main():
  board = Board()

  board.resolve()
  print(board)

  # part 1
  print(board.print_time())

if __name__ == "__main__":
  main()
