
# Paint Job Estimator
# Starting Out with Python, 6th Edition style
# This program estimates the cost of a paint job and
# writes the same estimate to <LastName>_PaintJobOutput.txt

import math


def get_float_input(prompt):
    """Ask the user for a positive float and validate."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("ERROR: value must be greater than 0.")
            else:
                return value
        except ValueError:
            print("ERROR: please enter a numeric value.")


def get_gallons_of_paint(square_feet, feet_per_gallon):
    """Return number of gallons needed (rounded up)."""
    gallons_needed = square_feet / feet_per_gallon
    gallons_needed = math.ceil(gallons_needed)
    return gallons_needed


def get_labor_hours(labor_hours_per_gallon, total_gallons):
    """Return total labor hours needed."""
    return labor_hours_per_gallon * total_gallons


def get_labor_cost(total_labor_hours, labor_charge_per_hour):
    """Return cost of labor."""
    return total_labor_hours * labor_charge_per_hour


def get_paint_cost(total_gallons, paint_price_per_gallon):
    """Return cost of paint."""
    return total_gallons * paint_price_per_gallon


def get_sales_tax_rate(state_code):
    """
    Return the sales-tax rate for the given state code.
    CT, MA, ME, NH, RI, VT as in the assignment.
    Anything else gets 0 tax.
    """
    state_code = state_code.upper()

    if state_code == "CT":
        return 0.06
    elif state_code == "MA":
        return 0.0625
    elif state_code == "ME":
        return 0.085
    elif state_code == "NH":
        return 0.0
    elif state_code == "RI":
        return 0.07
    elif state_code == "VT":
        return 0.06
    else:
        return 0.0


def show_cost_estimate(last_name,
                       state,
                       square_feet,
                       paint_price,
                       feet_per_gallon,
                       labor_hours_per_gallon,
                       gallons_needed,
                       total_labor_hours,
                       paint_cost,
                       labor_cost,
                       tax_rate,
                       tax_amount,
                       total_cost):
    """
    Display the estimate on screen and write the same
    information to <LastName>_PaintJobOutput.txt
    """

    # build all the lines once so we can print + write
    lines = []
    lines.append("PAINT JOB ESTIMATE")
    lines.append("-------------------")
    lines.append(f"Customer last name: {last_name}")
    lines.append(f"State: {state}")
    lines.append("")
    lines.append(f"Square feet of wall space: {square_feet:.2f}")
    lines.append(f"Paint price per gallon: ${paint_price:.2f}")
    lines.append(f"Square feet covered per gallon: {feet_per_gallon:.2f}")
    lines.append(f"Labor hours required per gallon: {labor_hours_per_gallon:.2f}")
    lines.append("")
    lines.append(f"Gallons of paint required: {gallons_needed}")
    lines.append(f"Total labor hours: {total_labor_hours:.2f}")
    lines.append(f"Paint cost: ${paint_cost:.2f}")
    lines.append(f"Labor cost: ${labor_cost:.2f}")
    lines.append(f"Subtotal (paint + labor): ${paint_cost + labor_cost:.2f}")
    lines.append(f"Sales tax rate: {tax_rate * 100:.2f}%")
    lines.append(f"Sales tax amount: ${tax_amount:.2f}")
    lines.append(f"TOTAL COST: ${total_cost:.2f}")

    # print to screen
    for line in lines:
        print(line)

    # write to file  <LastName>_PaintJobOutput.txt
    filename = f"{last_name}_PaintJobOutput.txt"
    with open(filename, "w") as outfile:
        for line in lines:
            outfile.write(line + "\n")

    print()
    print(f"Estimate has also been written to {filename}")


def main():
    print("Paint Job Estimator")
    print("-------------------")

    # Input section (all using get_float_input)
    square_feet = get_float_input("Enter square feet of wall space: ")
    paint_price = get_float_input("Enter price of paint per gallon: ")
    feet_per_gallon = get_float_input(
        "Enter how many square feet are covered per gallon: "
    )
    labor_hours_per_gallon = get_float_input(
        "Enter labor hours required per gallon of paint: "
    )
    labor_charge_per_hour = get_float_input(
        "Enter labor charge per hour: "
    )

    state = input("Enter the two-letter state code (CT, MA, ME, NH, RI, VT): ").strip()
    state = state.upper()

    last_name = input("Enter the customer's last name: ").strip().title()

    # Calculations
    gallons_needed = get_gallons_of_paint(square_feet, feet_per_gallon)
    total_labor_hours = get_labor_hours(labor_hours_per_gallon, gallons_needed)
    paint_cost = get_paint_cost(gallons_needed, paint_price)
    labor_cost = get_labor_cost(total_labor_hours, labor_charge_per_hour)
    subtotal = paint_cost + labor_cost

    tax_rate = get_sales_tax_rate(state)
    tax_amount = subtotal * tax_rate
    total_cost = subtotal + tax_amount

    # Output
    show_cost_estimate(last_name,
                       state,
                       square_feet,
                       paint_price,
                       feet_per_gallon,
                       labor_hours_per_gallon,
                       gallons_needed,
                       total_labor_hours,
                       paint_cost,
                       labor_cost,
                       tax_rate,
                       tax_amount,
                       total_cost)


# Call main so the program runs
if __name__ == "__main__":
    main()
