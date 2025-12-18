# Nathan Aponte
# Instructor: Cody Minahan, M. Ed
# Course: Python Programming - CIT-115-D04 - 2025FA
# Assignment: Distance Calculator (Distance = speed * time)
# This program prompts the user for speed and time, computes distance,
# and prints the result formatted to two decimal places.

def calculate_distance(speed, time):
    """Return the distance given speed and time (distance = speed * time)."""
    return speed * time

def main():
    print("Distance Calculator - Distance = speed × time")
    try:
        speed = float(input("Enter speed (units per hour, e.g., miles/hour): ").strip())
        time = float(input("Enter time (hours): ").strip())
    except ValueError:
        print("Error: Please enter numeric values for speed and time.")
        return
    if speed < 0 or time < 0:
        print("Error: Speed and time should be non-negative.")
        return
    distance = calculate_distance(speed, time)
    print(f"\nComputed distance: {distance:.2f} (same units as speed × time)")

if __name__ == '__main__':
    main()
