#!/usr/bin/python3

import fileinput
from itertools import combinations, pairwise
from enum import Enum, auto
from functools import cache
from collections import defaultdict

BOLD = '\033[1m'
END = '\033[0m'

RED = "#"
GREEN = "X"
UNKNOWN = "."
RECTANGLE = "O"
CORNER = BOLD+RECTANGLE+END

class State(Enum):
  OUTSIDE = auto()
  ON_BORDER = auto()
  FOLLOWING_BORDER = auto()
  INSIDE = auto()

  @staticmethod
  def swap(state):
    return {
      State.OUTSIDE: State.INSIDE,
      State.INSIDE: State.OUTSIDE
    }[state]

class Floor:
  @staticmethod
  def area(tile1, tile2):
    return (abs(tile1[0]-tile2[0]) + 1) * (abs(tile1[1]-tile2[1]) + 1)
  
  @staticmethod
  def walk_rectangle(tile1, tile2):
    left, right = sorted((tile1[0], tile2[0]))
    top, bottom = sorted((tile1[1], tile2[1]))

    return ((x, y) for x in range(left, right + 1) for y in range(top, bottom + 1))

  @staticmethod
  def connection(tile1, tile2):
    if tile1[0] == tile2[0]: # vertical line
      top, bottom = sorted((tile1[1], tile2[1]))
      return { (tile1[0], y) for y in range((top + 1), bottom) }
    assert tile1[1] == tile2[1] # no diagonal lines
    left, right = sorted((tile1[0], tile2[0]))
    return { (x, tile1[1]) for x in range((left + 1), right) }

  def __init__(self, red_tiles):
    self.red_tiles = red_tiles
    self.top = min(tile[1] for tile in self.red_tiles)
    self.left = min(tile[0] for tile in self.red_tiles)
    self.right = max(r[0] for r in self.red_tiles) + 1
    self.bottom = max(r[1] for r in self.red_tiles) + 1
    self.areas = sorted(
      tuple(
        (Floor.area(tile1, tile2), tile1, tile2) 
        for tile1, tile2 in combinations(self.red_tiles, 2)
      ),
      reverse = True
    )
    self.reset()

  def reset(self):
    self.green_borders = set()
    self.green_tiles = set()
    self.corners = None
    self.show_inner_greens = False
    self.scan_progress = defaultdict(lambda: (None, State.OUTSIDE, None, None))
    self.is_red_or_green.cache_clear()

  def __str__(self):
    return "\n".join(
      "".join(self.symbol((x,y)) for x in range(self.left - 2, self.right + 2))
      for y in range(self.top - 1, self.bottom + 1)
    )

  def largest_area(self):
    return Floor.area(*self.corners)

  def is_in_rectangle(self, tile):
    return tile in Floor.walk_rectangle(*self.corners)

    left, right = sorted(c[0] for c in self.corners)
    top, bottom = sorted(c[1] for c in self.corners)

    return left <= x <= right and top <= y <= bottom

  def symbol(self, tile):
    if self.corners:
      if tile in self.corners:
        return CORNER
      elif self.is_in_rectangle(tile):
        return RECTANGLE
    if tile in self.red_tiles:
      return RED
    if self.green_borders and tile in self.green_borders:
      return GREEN
    if self.show_inner_greens and self.is_red_or_green(tile):
      return GREEN
    return UNKNOWN

  @cache
  def is_red_or_green(self, tile):
    #print(tile)
    borders = set(self.red_tiles) | self.green_borders
    if tile in borders or tile in self.green_tiles:
      return True
    x, y = tile
    if not self.left <= x < self.right:
      return False
    if not self.top <= y < self.bottom:
      return False
    left, state, previous_state, direction = self.scan_progress[y]
    if left is None:
      left = min(t[0] for t in borders if t[1] == y)
    right = max(t[0] for t in borders if t[1] == y)
    if x > right:
      return False
    for x1 in range(left, x + 1):
      if state == State.OUTSIDE or state == State.INSIDE:
        if (x1, y) in borders:
          direction = (x1, y + 1) in borders
          previous_state = state
          state = State.ON_BORDER
      elif state == State.ON_BORDER:
        if (x1, y) in borders:
          state = state.FOLLOWING_BORDER
        else:
          # we've crossed a single line border
          state = State.swap(previous_state)
      elif state == state.FOLLOWING_BORDER:
        if not (x1, y) in borders:
          # we come off a border we've been following
          # direction of the turn determines whether we return to previous state or
          # change from outside to inside or vice versa
          if direction == ((x1 - 1, y + 1) in borders):
            # return to previous state
            state = previous_state
          else:
            # change state
            state = State.swap(previous_state)
      if state == state.INSIDE:
        # we're inside, possibly we just entered  
        self.green_tiles.add((x1, y))
    # save our progress
    self.scan_progress[y] = (x, state, previous_state, direction)
    return tile in self.green_tiles
    
  def find_largest_rectangle(self, only_red_or_green = False):
    if only_red_or_green:
      for _, tile1, tile2 in self.areas:
        print(self.is_red_or_green.cache_info())
        print()
        print(tile1, tile2, _)
        # walk edges first)
        left, right = sorted((tile1[0], tile2[0]))
        top, bottom = sorted((tile1[1], tile2[1]))
        for first, second in (
          ((left, top), (right, top)), 
          ((left, bottom), (right, bottom)), 
          ((left, top), (left, bottom)), 
          ((right, top), (right, bottom))
        ):
          print(self.is_red_or_green.cache_info())
          print("checking next edge")
          if not all(self.is_red_or_green(tile) for tile in sorted(Floor.connection(first, second))):
            break
        else:
          # all edges were green
          print(self.is_red_or_green.cache_info())
          print("checking rest of rectangle")
          if all(self.is_red_or_green(tile) for tile in Floor.walk_rectangle(tile1, tile2)):
            # whole rectangle is green, break out of loop over rectangles
            break
    else:
      _, tile1, tile2 = self.areas[0]
    self.corners = (tile1, tile2)

  def find_green_borders(self):
    for r1, r2 in pairwise(self.red_tiles + [ self.red_tiles[0] ]):
      self.green_borders |= Floor.connection(r1, r2)
    
def main():
  floor = Floor([tuple(map(int, line.split(","))) for line in fileinput.input()])

  verbose = len(floor.red_tiles) < 10
  #verbose = False
  if verbose:
    print("Initial state:")
    print(floor)
    print()

  # part 1
  floor.find_largest_rectangle()
  if verbose:
    print("Largest rectangle without regarding green tiles:")
    print(floor)
    print()
  print(f"Area: {floor.largest_area()}")

  # part 2
  floor.reset()
  print("borders")
  floor.find_green_borders()
  if verbose:
    print()
    print("Green borders added:")
    print(floor)
    print()

  print("filling in")
  floor.show_inner_greens = True
  if verbose:
    print()
    print("All green tiles filled in:")
    print(floor)
    print()

  print("searching largest rectangle")
  floor.find_largest_rectangle(only_red_or_green = True)
  if verbose:
    print("Largest rectangle with regarding green tiles:")
    print(floor)
    print()
  print(f"Area: {floor.largest_area()}")

if __name__ == "__main__":
  main()
