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

  while len(seed) < pw_start + pw_length:
    seed += seed[n-1:2*n-1][::-1]
    n += 1

  return seed

def main():
  seed, pw_start, pw_length = read_input()

  # part 1
  print(expand(seed, pw_start, pw_length)[pw_start-1:pw_start+pw_length-1])

if __name__ == "__main__":
  main()
