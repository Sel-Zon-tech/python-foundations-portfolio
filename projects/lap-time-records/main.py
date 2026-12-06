"""Record exercise lap times, save/load text files, and calculate statistics.

Portfolio adaptation of a first-year Python practical exercise.
"""


def print_menu():
    print("--------- Menu ----------")
    print("a) Add a new test subject")
    print("s) Show all information")
    print("r) Read from file")
    print("w) Write to file")
    print("t) Statistics")
    print("q) Quit")
    print("-------------------------")


def new_test_subject():
    number = input("Number: ")
    time = int(input("Time: "))
    return (number, time)


def print_test_subjects(test_subjects):
    print("---- Registered test subjects ----")
    if not test_subjects:
        print("No test subjects found")
    for number, time in test_subjects:
        print(f"Number : {number:>5}")
        print(f"Time   : {time:>5}")
        print()


def write_data(test_subjects, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for number, time in test_subjects:
            file.write(f"{number}\n{time}\n")


def read_data(filename):
    records = []
    with open(filename, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file]
    if len(lines) % 2:
        raise ValueError("Incomplete record in file.")
    for i in range(0, len(lines), 2):
        records.append((lines[i], int(lines[i + 1])))
    return records


def statistics(test_subjects):
    if not test_subjects:
        print("No records available for statistics.")
        return
    times = [time for _, time in test_subjects]
    print(f"Average lap time: {sum(times) / len(times):.1f} minutes")
    print(f"(Min: {min(times)} minutes, Max: {max(times)} minutes)")
    groups = [
        sum(time <= 10 for time in times),
        sum(11 <= time <= 20 for time in times),
        sum(time >= 21 for time in times),
    ]
    summary = ", ".join(
        f"Group {index}: {count / len(times) * 100:.1f}% ({count})"
        for index, count in enumerate(groups, start=1)
    )
    print(f"({summary})")


def main():
    test_subjects = []
    while True:
        print_menu()
        choice = input("Choose an option: ").strip().lower()
        try:
            if choice == "a":
                test_subjects.append(new_test_subject())
            elif choice == "s":
                print_test_subjects(test_subjects)
            elif choice == "r":
                test_subjects = read_data(input("Filename: "))
                print("*** Data read from file ***")
            elif choice == "w":
                write_data(test_subjects, input("Filename: "))
                print("*** Data written to file ***")
            elif choice == "t":
                filename = input("Filename: ")
                statistics(read_data(filename))
            elif choice == "q":
                break
            else:
                print("Invalid choice, please try again.")
        except (OSError, ValueError) as error:
            print(f"Could not complete the operation: {error}")


if __name__ == "__main__":
    main()
