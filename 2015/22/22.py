#!/usr/bin/python3

import sys

PLAYER_WINS = 1
BOSS_WINS = -1

class Gamestate:
  def __init__(self, 
      player_hp, player_mana, 
      boss_hp, boss_damage, 
      shield = 0, poison = 0, recharge = 0, 
      history = [],
      mana_spent = 0,
      armor = 0
    ):
    self.player_hp = player_hp
    self.player_mana = player_mana
    self.boss_hp = boss_hp
    self.boss_damage = boss_damage
    self.shield = shield
    self.poison = poison
    self.recharge = recharge
    self.history = history
    self.mana_spent = mana_spent
    self.armor = armor

  def __str__(self):
    return f"Game ({self.player_hp=}, {self.player_mana=}, {self.boss_hp=}, {self.shield=}, {self.poison=}, {self.recharge=}, {self.mana_spent=})"

  def __repr__(self):
    return str(self)

  def cast_magic_missile(self):
    self.boss_hp -= 4

  def cast_drain(self):
    self.boss_hp -= 2
    self.player_hp += 2

  def cast_shield(self):
    self.shield = 6

  def cast_poison(self):
    self.poison = 6

  def cast_recharge(self):
    self.recharge = 5

  SPELLS = { # tuples of spells, associated costs, and condition 
    (cast_magic_missile, 53, "Magic Missile, dealing 4 damage", lambda x: True),
    (cast_drain, 73, "Drain, dealing 2 damage, and healing 2 hit points", lambda x: True),
    (cast_shield, 113, "Shield, increasing armor by 7", lambda x: x.shield == 0),
    (cast_poison, 173, "Poison", lambda x: x.poison == 0),
    (cast_recharge, 229, "Recharge", lambda x: x.recharge == 0)
  }
  
  def copy(self):
    return Gamestate(
      self.player_hp, self.player_mana,
      self.boss_hp, self.boss_damage,
      self.shield, self.poison, self.recharge,
      self.history.copy(),
      self.mana_spent,
      self.armor
    )

  def handle_effects(self, verbose = False):
    """handles effects and returns armor value for this turn"""
    if self.shield:
      self.shield -= 1
      if verbose:
        print(f"Shield's timer is now {self.shield}")
      self.armor = 7
    else:
      self.armor = 0
    if self.poison:
      self.poison -= 1
      if verbose:
        print(f"Poison deals 3 damage; its timer is now {self.poison}.")
      self.boss_hp -= 3
    if self.recharge:
      self.recharge -= 1
      if verbose:
        print(f"Recharge provides 101 mana; its timer is now {self.recharge}.")
      self.player_mana += 101

  def turn(self, spell, cost, name, verbose = False):
    # player goes first
    if verbose:
      print("-- Player turn --")
      print(f"- Player has {self.player_hp} hit points, {self.armor} armor, {self.player_mana} mana")
      print(f"- Boss has {self.boss_hp} hit points")
    self.handle_effects(verbose = verbose)
    if verbose:
      print(f"Player casts {name}.")
      print()
    self.history.append((spell, cost, name))
    self.player_mana -= cost
    self.mana_spent += cost
    spell(self)
    if self.boss_hp <= 0:
      return PLAYER_WINS # player wins
    # boss's turn
    if verbose:
      print("-- Boss turn --")
      print(f"- Player has {self.player_hp} hit points, {self.armor} armor, {self.player_mana} mana")
      print(f"- Boss has {self.boss_hp} hit points")
    self.handle_effects(verbose = verbose)
    if self.boss_hp <= 0:
      return PLAYER_WINS # player wins
    damage = max(1, self.boss_damage - self.armor)
    if verbose:
      print(f"Boss attacks for {damage} damage.")
      print()
    self.player_hp -= damage
    if self.player_hp <= 0:
      return BOSS_WINS # boss wins

  def get_possible_spells(self):
    return [ (spell, cost, name) for spell, cost, name, validate in self.SPELLS if cost <= self.player_mana and validate(self) ]

  def find_wins(self):
    results = []
    for spell, cost, name in self.get_possible_spells():
      new_state = self.copy()
      if (result := new_state.turn(spell, cost, name)) == PLAYER_WINS:
        results.append(new_state)
      elif result != BOSS_WINS:
        results += new_state.find_wins()
    #breakpoint()
    return results

  def replay(self, history):
    game = self.copy()
    for spell, cost, name in history:
      game.turn(spell, cost, name, verbose = True)

def main():
  player_hp, player_mana, boss_hp, boss_damage = map(int, sys.argv[1:])
  game = Gamestate(player_hp, player_mana, boss_hp, boss_damage)
  #breakpoint()

  # part 1
  cheapest = min(game.find_wins(), key = lambda x: x.mana_spent)
  game.replay(cheapest.history)
  print()
  print(f"Total mana spent on {len(cheapest.history)} spells: {cheapest.mana_spent}")

if __name__ == "__main__":
  main()
