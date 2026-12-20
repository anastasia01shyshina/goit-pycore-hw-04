#Task 1 
def calculate_salary_stats(file_path):
    try:
        salaries = []

        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                name, salary = line.split(",")
                salaries.append(float(salary))

        if not salaries:
            return 0, 0

        total_salary = sum(salaries)
        average_salary = total_salary / len(salaries)

        return total_salary, average_salary

    except FileNotFoundError:
        print("File not found.")
        return 0, 0

    except UnicodeDecodeError:
        print("File encoding error.")
        return 0, 0

    except ValueError:
        print("Invalid data format.")
        return 0, 0


total, average = calculate_salary_stats("salary.txt")

print(f"Загальна сума заробітної плати: {total}")
print(f"Середня заробітна плата: {average}")


#Task 2

def get_cats_info(path):
    cats_info = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                cat_id, name, age = line.split(",")

                cats_info.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })

        return cats_info

    except FileNotFoundError:
        print("File not found.")
        return []

    except UnicodeDecodeError:
        print("File encoding error.")
        return []

    except ValueError:
        print("Invalid data format.")
        return []

    except OSError:
        print("Error while reading the file.")
        return []


cats_info = get_cats_info("koty")
print(cats_info)

#Task 4

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.lower()
    return cmd, *args


def add_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command. Use: add username phone"

    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command. Use: change username phone"

    name, phone = args

    if name not in contacts:
        return "Contact not found."

    contacts[name] = phone
    return "Contact updated."


def show_phone(args, contacts):
    if len(args) != 1:
        return "Invalid command. Use: phone username"

    name = args[0]

    if name not in contacts:
        return "Contact not found."

    return contacts[name]


def show_all(contacts):
    if not contacts:
        return "No contacts saved."

    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")

    return "\n".join(result)


def main():
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()

        if not user_input:
            print("Invalid command.")
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            if args:
                print("Invalid command.")
            else:
                print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            if args:
                print("Invalid command.")
            else:
                print(show_all(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
