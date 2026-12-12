# Yes—the Enigma machine’s rotors are essentially three interlocking 26-hour clocks running on modular arithmetic, though they step by addition rather than multiplication, and include a mechanical quirk that breaks the pure mathematical cycle.
# Here is how your clock math connects directly to the Enigma machine—and how you can model it in Python.

# How Enigma Uses Clock Math

# • A 26-Hour Clock (Modulo 26): Instead of 12 hours, each Enigma rotor has 26 contacts for the letters A–Z (0 through 25). Every time you press a key, the right-hand rotor clicks forward by 1 step (+1 mod 26), wrapping back to 0 (A) after 25 (Z).
# • Additive vs. Multiplicative Cycles: In our earlier examples (7 × 7), we multiplied repeatedly to see how fast a number returned to 1. The Enigma rotors add +1 per keypress. Because 1 and 26 share no factors, a single rotor takes all 26 steps to return to its starting letter.
# • Permutations (Scrambling) and Inverses: Inside each rotor is a tangled web of 26 wires. Mathematically, this is a bijective permutation modulo 26. Because the electrical signal goes into the rotors, bounces off a reflector, and travels backwards through the same rotors, the machine relies on modular inverse functions to unscramble letters.
# • Alan Turing and Marian Rejewski's Breakthrough: Polish mathematician Marian Rejewski (and later Alan Turing at Bletchley Park) cracked Enigma by analyzing permutation cycles—essentially measuring the exact loop lengths of letters bouncing through the rotors, just like we measured the 2-step and 4-step loops on our 12-hour clock.

# The "Double-Stepping" Flaw in the Clockwork

# If Enigma's three rotors worked like a pure odometer (or a clock with seconds, minutes, and hours), they would repeat their combined starting position after:
# \(26\times 26\times 26=17,576\text{\ keypresses}\)
# However, due to a mechanical quirk in the pawl-and-ratchet mechanism known as double-stepping, the middle rotor advances twice in a row whenever it triggers the left rotor. This shortens the true master cycle from 17,576 down to:
# \(26\times 25\times 26=16,900\text{\ keypresses}\)

def enigma_odometer_cycle(notch_r=16, notch_m=4):
  """Counts exact steps before Enigma's 3 dials (26-hour clocks) repeat."""
  # Start all three dials at position 0 (A, A, A)
  left, middle, right = 0, 0, 0
  steps = 0

  while True:
    steps += 1

    # Check notches BEFORE stepping (standard Enigma mechanical rule)
    middle_at_notch = middle == notch_m
    right_at_notch = right == notch_r

    # Left dial steps if middle dial is at its notch
    if middle_at_notch:
      left = (left + 1) % 26

    # Middle dial steps if right dial is at notch OR if middle itself is at notch (double-step!)
    if right_at_notch or middle_at_notch:
      middle = (middle + 1) % 26

    # Right dial always steps by +1 mod 26 on every keypress
    right = (right + 1) % 26

    # Stop when all three clocks return to (0, 0, 0)
    if (left, middle, right) == (0, 0, 0):
      break

  return steps

print(f"Total keypresses before 3-dial cycle repeats: {enigma_odometer_cycle():,}")
# Output: Total keypresses before 3-dial cycle repeats: 16,900
