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
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ROTOR = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"  # Scrambled 26-hour dial
REFLECTOR = "YRUHQSLDPXNGOKMIEBFZCWVJAT"  # 13 pairs of mirrored letters

MESSAGE_TO_ENCRYPT = "Hello World"

def simple_enigma(message, start_pos=0):
  result = ""
  pos = start_pos

  for letter in message.upper():
    if letter not in ALPHABET:
      continue

    # 1. Click the 26-hour dial forward by 1 step
    pos = (pos + 1) % 26

    # 2. Go IN through the rotated dial (add pos mod 26)
    step_in = (ALPHABET.index(letter) + pos) % 26
    wired = ROTOR[step_in]
    out_of_rotor = (ALPHABET.index(wired) - pos) % 26

    # 3. Bounce off the mirror (Reflector)
    bounced = ALPHABET.index(REFLECTOR[out_of_rotor])

    # 4. Go BACKWARD through the dial (reverse wiring)
    back_in = (bounced + pos) % 26
    unwired = ROTOR.index(ALPHABET[back_in])
    final_num = (unwired - pos) % 26

    result += ALPHABET[final_num]

  return result

# Test it! Encrypting and decrypting use the exact same function:
secret = simple_enigma(MESSAGE_TO_ENCRYPT, start_pos=0)
print("Encrypted:", secret)
print("Decrypted:", simple_enigma(secret, start_pos=0))


