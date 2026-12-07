#!/usr/bin/env python3

import fileinput
import re

import networkx as nx
import matplotlib.pyplot as plt

from math import sqrt
from itertools import combinations

from P import P

def read_connections():
  connections = nx.Graph()
  for line in fileinput.input():
    source, *destinations = re.split("-|,",line.strip())
    for destination in destinations:
      connections.add_edge(source.rstrip(":"), destination)
  return connections

def part2(connections):

  POSITIONS = {
    '1': P(47,30),
    '2': P(29,59),
    '3': P(56,35)
  }

  pos = dict()

  corners = [ node for node in connections.nodes if connections.degree(node) == 2 ]
  
  size = int(sqrt(len(connections.nodes)))

  edges = [ nx.shortest_path(connections, a, b)
            for a,b in combinations(corners,2)
            if len(nx.shortest_path(connections,a,b)) == size
          ]
  
  top_edge = edges[0]
  bottom_edge = [ edge for edge in edges if top_edge[0] not in edge and top_edge[-1] not in edge ][0]

  if len(nx.shortest_path(c,top_edge[0],bottom_edge[0])) > size:
    bottom_edge.reverse()

  for column, (top, bottom) in enumerate(zip(top_edge, bottom_edge)):
    for row, node in enumerate(nx.shortest_path(c, top, bottom)):
      pos[node] = P(column, row)

  offset = POSITIONS['1'] - pos['1']
  scale = tuple( transformed / original for transformed, original in zip(POSITIONS['2']-POSITIONS['1'], pos['2']-pos['1']) )

  return pos,scale,offset,POSITIONS

def main():
  connections = read_connections()

  # part 1
  print(nx.center(connections))

if __name__ == "__main__":
  main()
