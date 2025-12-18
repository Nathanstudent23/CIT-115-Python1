# Nathan Aponte
# Instructor: Cody Minahan, M. Ed
# Course: Python Programming - CIT-115-D04 - 2025FA
# Assignment: Inter Planetary Weights
# This program computes a person\'s weight on different planets
# by multiplying Earth weight by surface gravity factors.

# Named constants for planet surface gravity factors (named per book rules)
MERCURY = 0.38
VENUS   = 0.91
MOON    = 0.165
MARS    = 0.38
JUPITER = 2.34
SATURN  = 0.93
URANUS  = 0.92
NEPTUNE = 1.12
PLUTO   = 0.066

# Input: get user name and Earth weight
s_name = input('Enter your name: ').strip()
f_earth_weight = float(input('Enter your Earth weight (e.g., 70.5): ').strip())

# Processing: calculate weights on each planet (no loops used per instructions)
f_mercury = f_earth_weight * MERCURY
f_venus   = f_earth_weight * VENUS
f_moon    = f_earth_weight * MOON
f_mars    = f_earth_weight * MARS
f_jupiter = f_earth_weight * JUPITER
f_saturn  = f_earth_weight * SATURN
f_uranus  = f_earth_weight * URANUS
f_neptune = f_earth_weight * NEPTUNE
f_pluto   = f_earth_weight * PLUTO

# Output: formatted display
print()
print(f"{s_name} on the Solar System's:")
print()
print(f"{'Planet':15}{'Weight':>10}")
print(f"{'Mercury':15}{f_mercury:10.2f}")
print(f"{'Venus':15}{f_venus:10.2f}")
print(f"{'Moon':15}{f_moon:10.2f}")
print(f"{'Mars':15}{f_mars:10.2f}")
print(f"{'Jupiter':15}{f_jupiter:10.2f}")
print(f"{'Saturn':15}{f_saturn:10.2f}")
print(f"{'Uranus':15}{f_uranus:10.2f}")
print(f"{'Neptune':15}{f_neptune:10.2f}")
print(f"{'Pluto':15}{f_pluto:10.2f}")
