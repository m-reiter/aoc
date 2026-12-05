#!/usr/bin/python3

import fileinput
import re

from itertools import chain, product
from collections import defaultdict

class Button:

  def __init__(self, label):
    
    self.label = label

    label = label[1:-1]
    numbers = re.findall("[0-9]+", label)

    if label.startswith("*"):
      self.process = lambda x: str(int(x) * int(numbers[0]))
    elif label.startswith("/"): 
      self.process = lambda x: str(int(x) // int(numbers[0]))
    elif "->" in label:
      self.process = lambda x: x.replace(numbers[0], numbers[1])
    elif label == "oct":
      self.process = lambda x: oct(int(x))[2:]
    elif label == "bksp":
      self.process = lambda x: x[:-1] or "0"
    else:
      self.process = lambda x: ("" if x == "0" else x) + numbers[0]

  def __repr__(self):
    return f'Button("{self.label}")'

def combinations(buttons, max=3):
  return list(chain.from_iterable(
    product(buttons, repeat = n) for n in range(max+1)
  ))

def part1(buttons, verbose=False):

  possible_results = defaultdict(list)

  for combo in combinations(buttons):
    state = "0"
    for button in combo:
      state = button.process(state)
    possible_results[int(state)].append("".join(button.label for button in combo))

  if verbose:
    print()
    for i in sorted(possible_results.keys()):
      print(f"{i}: {possible_results[i][0] or '(no buttons pushed)'}")
    print()

  return sum(possible_results.keys())

def get_next_states(processed, states, buttons):

  new_states = set()
  processed |= states

  for state in states:
    for button in buttons:
      new_state = button.process(state)
      if len(new_state) < 5 and new_state not in processed:
        new_states.add(new_state)

  return processed, new_states

def part2(buttons):

  processed = set()
  states = { "0" }

  while states:
    processed, states = get_next_states(processed, states, buttons)

  return sum(map(int, processed))

def main():
  buttons = [ Button(label) for label in fileinput.input().readline().strip().split(" ") ]

  # part1
  print(part1(buttons,True))

  # part2
  print(part2(buttons))

if __name__ == "__main__":
  main()
