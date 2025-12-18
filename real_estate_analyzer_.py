
# BDJ Real Estate Sales Analyzer
# CIT-115 - Lists and Real Estate Analyzer

def getFloatInput(prompt):
    """Ask the user for a positive float and return it."""
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Error: value must be greater than 0.")
            else:
                return value

        except ValueError:
            print("Error: please enter a number (no letters).")


def getMedian(num_list):
    """Return the median of the values in num_list."""
    # Make a copy so we don't change the original list order
    values = num_list[:]
    values.sort()

    count = len(values)
    middle = count // 2

    # odd number of items
    if count % 2 == 1:
        median_value = values[middle]
    else:
        # even number of items: average of the two middle values
        median_value = (values[middle - 1] + values[middle]) / 2

    return median_value


def main():
    print("BDJ Real Estate Sales Analyzer")
    print("------------------------------")

    sales_list = []

    # data entry loop
    more = "y"
    while more.lower() == "y":
        sale = getFloatInput("Enter property sales value: ")
        sales_list.append(sale)

        more = input("Do you want to enter another sale? (y/n): ")
        while more.lower() not in ("y", "n"):
            print("Please enter y or n.")
            more = input("Do you want to enter another sale? (y/n): ")

    if len(sales_list) == 0:
        print("No sales were entered.")
        return

    # show original list
    print("\nOriginal sales list:")
    print(sales_list)

    # sort the list in place
    sales_list.sort()

    # show sorted list one per line as currency
    print("\nSorted sales list:")
    for sale in sales_list:
        print("$" + format(sale, ",.2f"))

    # calculations
    count = len(sales_list)
    total = sum(sales_list)
    minimum = sales_list[0]
    maximum = sales_list[-1]
    average = total / count
    median = getMedian(sales_list)
    commission = total * 0.03

    # output as currency with 2 decimals
    print("\nNumber of sales:", count)
    print("Minimum sale:          $" + format(minimum, ",.2f"))
    print("Maximum sale:          $" + format(maximum, ",.2f"))
    print("Total of all sales:    $" + format(total, ",.2f"))
    print("Average sale:          $" + format(average, ",.2f"))
    print("Median sale:           $" + format(median, ",.2f"))
    print("Total commission (3%): $" + format(commission, ",.2f"))


# call main
if __name__ == "__main__":
    main()
