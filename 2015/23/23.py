#!/usr/bin/python3

import fileinput
from dataclasses import dataclass

@dataclass
class Instruction:
  has_register: bool
  has_offset: bool
  method: ...

class Computer:
  def __init__(self, program):
    self.program = []
    for line in program:
      instruction, *arguments = line.strip().split()
      function, needs_register, needs_offset = Computer.INSTRUCTIONS[instruction]
      if needs_register:
        arguments[0] = arguments[0][0]
      if needs_offset:
        arguments[needs_register] = int(arguments[needs_register])
      self.program.append((function, *arguments))
    self.reset()

  def reset(self, a = 0):
    self.registers = { 'a': a, 'b':0 }
    self.pc = 0
  
  def run(self):
    while 0 <= self.pc < len(self.program):
      self.pc += self.execute()

  def execute(self):
    function, *arguments = self.program[self.pc]
    offset = function(self, *arguments)
    return offset if offset else 1
    if offset:
      self.pc += offset
    else:
      self.pc += 1

  def hlf(self, register):
    self.registers[register] //= 2

  def tpl(self, register):
    self.registers[register] *= 3

  def inc(self, register):
    self.registers[register] += 1

  def jmp(self, offset):
    return offset

  def jie(self, register, offset):
    if self.registers[register] % 2 == 0:
      return offset

  def jio(self, register, offset):
    if self.registers[register] == 1:
      return offset

  INSTRUCTIONS = { # map each instruction to class function and whether it needs a register and an offset
    # name  function needs register needs offset
    'hlf':  (hlf,    True,          False),
    'tpl':  (tpl,    True,          False),
    'inc':  (inc,    True,          False),
    'jmp':  (jmp,    False,         True),
    'jie':  (jie,    True,          True),
    'jio':  (jio,    True,          True)
  }

def main():
  computer = Computer(fileinput.input())

  # part 1
  computer.run()
  print(computer.registers['b'])

  # part 2
  computer.reset(1)
  computer.run()
  print(computer.registers['b'])

if __name__ == "__main__":
  main()
