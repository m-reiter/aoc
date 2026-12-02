#!/usr/bin/env python3

import fileinput
import networkx as nx

def read_connections():
  connections = nx.DiGraph()
  for line in fileinput.input():
    source, *destinations = line.strip().split()
    for destination in destinations:
      connections.add_edge(source.rstrip(":"), destination)
    if "out" in destinations:
      assert len(destinations) == 1
  return connections

def find_backward_paths(connections,  path = [ "out" ], destination = "you"):
  steps = [ _from for _from, _to in connections.items() if path[-1] in _to ]
  paths = []
  for step in steps:
    new_path = path + [ step ]
    if step == destination:
      paths.append(new_path)
    elif not step in path:
      paths.extend(find_backward_paths(connections, new_path, destination))
  #breakpoint()
  return paths
  return [ find_backward_paths(connections, path + [ step ], destination)
           for step in steps if not step in path ]

def main():
  connections = read_connections()

  # part 1
  if "you" in connections.nodes:
    print(len(list(nx.all_simple_paths(connections,"you","out"))))

  # part 2
  if "svr" in connections.nodes:
    paths = [ path for path in nx.all_simple_paths(connections, "svr", "out") if "dac" in path and "fft" in path ]
    print(len(paths))

if __name__ == "__main__":
  main()
