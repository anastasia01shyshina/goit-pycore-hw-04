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

