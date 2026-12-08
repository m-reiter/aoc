#!/usr/bin/python3

import fileinput
import re

SEED = re.compile(r"Seed: ([a-z]+)")
PW_START = re.compile(r"Password start: (\d+)")
PW_LENGTH = re.compile(r"Password length: (\d+)")

def read_input():

  with fileinput.input() as i:
    seed = SEED.match(i.readline()).group(1)
    pw_start = int(PW_START.match(i.readline()).group(1))
    pw_length = int(PW_LENGTH.match(i.readline()).group(1))

  return seed, pw_start, pw_length

def expand(seed, pw_start, pw_length):
  
  n = 1

  while len(seed) < pw_start + pw_length - n:
    print("100000000000000")
    print(n + len(seed))
    seed += seed[:n][::-1]
    seed = seed[1:]
    n += 1

  return n, seed

def main():
  seed, pw_start, pw_length = read_input()

  # part 1
  offset, code = expand(seed, pw_start, pw_length)
  print(code[pw_start-offset:pw_start-offset+pw_length])

  # part 2
  pw_start += 100000000000000
  offset, code = expand(seed, pw_start, pw_length)
  print(code[pw_start-offset:pw_start-offset+pw_length])

if __name__ == "__main__":
  main()
