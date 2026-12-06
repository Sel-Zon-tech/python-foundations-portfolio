"""Shopping list with quantity, cost, and price statistics.

Portfolio adaptation of a first-year Python practical exercise.
"""


def main():
    title = input("Enter the title: ")
    items = []
    total_cost = 0.0
    total_units = 0
    prices = []

    while True:
        print("\n1. Add an item")
        print("2. Print currently added items")
        print("3. Finished")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            item = input("Enter an item: ")
            try:
                price = float(input("How much is the item? "))
                count = int(input("How many do you want? "))
            except ValueError:
                print("Please enter a valid price and quantity.")
                continue
            if price < 0 or count <= 0:
                print("Price must not be negative and quantity must be positive.")
                continue
            items.append(item)
            prices.append(price)
            total_cost += price * count
            total_units += count
        elif choice == "2":
            print("Currently added items:")
            print("\n".join(items))
        elif choice == "3":
            print("-" * 20)
            print(f"{title:^20}")
            print("-" * 20)
            print("\n".join(items))
            print(f"Total cost: {total_cost:.2f} SEK")
            print(f"{'Units':<10}: {total_units}")
            if prices:
                average_unit_price = total_cost / total_units
                print(
                    f"Price info: {min(prices):.2f} (Low) / "
                    f"{max(prices):.2f} (High) / "
                    f"{average_unit_price:.2f} (Weighted average) SEK"
                )
            break
        else:
            print("Error: Invalid choice, please try again.")


if __name__ == "__main__":
    main()
