#!/usr/bin/python3

import fileinput

from collections import Counter
from functools import reduce
from operator import mul

def main():
  values = [ int(line.strip()) for line in fileinput.input() ]

  # part 1
  counts = Counter(values)
  most_common = counts.most_common()
  print(reduce(mul, [ c[0] for c in most_common[:3] ]))

  # part 2
  print(reduce(mul, [ c[0] for c in most_common[-3:] ]))

if __name__ == "__main__":
  main()
