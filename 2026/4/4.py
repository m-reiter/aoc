#!/usr/bin/python3

import fileinput

from more_itertools import chunked

class Mismatch(Exception):
  pass

def lowest_cost(barcode):
  for n in range(1,len(barcode)):
    instructions = list(barcode[:n])

    try:
      for chunk in chunked(barcode, n):
        for index, (instruction, b) in enumerate(zip(instructions, chunk)):
          instructions[index] = b if instruction == "?" else instruction
          chunk[index] = instruction if b == "?" else b
        if instructions[:len(chunk)] != chunk:
          raise Mismatch
    except Mismatch:
      continue
    else:
      return instructions

  return barcode

def main():
  barcodes = [ line.strip() for line in fileinput.input() ]

  # part 1
  print(sum(len(lowest_cost(barcode)) for barcode in barcodes))

  # part 2
  print(len(lowest_cost("".join(barcodes))))

if __name__ == "__main__":
  main()
