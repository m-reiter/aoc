#!/usr/bin/python3

import fileinput

def read_connections():
  connections = {}
  for line in fileinput.input():
    source, *destinations = line.strip().split()
    connections[source.rstrip(":")] = destinations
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
  print(len(find_backward_paths(connections)))

if __name__ == "__main__":
  main()
