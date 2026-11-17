import math


def parse_rental(text):
    if not isinstance(text, str):
        raise TypeError("rental must be a string")
    if text.count(":") != 1:
        raise ValueError("rental must contain exactly one ':'")

    unit, months_text = text.split(":")
    unit = unit.strip()
    months_text = months_text.strip()
    if not unit or not months_text:
        raise ValueError("unit and months are required")

    months = float(months_text)
    if not math.isfinite(months):
        raise ValueError("months must be finite")
    return unit.title(), months

def duration_average(months_csv):
    if not isinstance(months_csv, str):
        raise TypeError("months must be a comma-separated string")

    entries = months_csv.split(",")
    if any(not entry.strip() for entry in entries):
        raise ValueError("months cannot contain empty values")

    values = [int(entry.strip()) for entry in entries]
    return sum(values) // len(values)

def payable_rent(text):
    if not isinstance(text, str):
        raise TypeError("rent must be a string")
    if text.count("|") != 1:
        raise ValueError("rent must contain exactly one '|'")

    rent_text, discount_text = (part.strip() for part in text.split("|"))
    if not rent_text or not discount_text:
        raise ValueError("rent and discount are required")

    rent = float(rent_text)
    discount = float(discount_text)
    if not math.isfinite(rent) or not math.isfinite(discount):
        raise ValueError("rent and discount must be finite")

    total = rent * 1.18 - discount
    return max(total, 0)

def main():
    print("==== Running parse_rental ====")
    user_input = input("Enter unit:months (e.g. medium:6): ")
    result = parse_rental(user_input)
    print("Unit and Months:", result)

    print("\n==== Running duration_average ====")
    user_input = input("Enter rental months as CSV (e.g. 3,6,12): ")
    result = duration_average(user_input)
    print("Average Duration:", result)

    print("\n==== Running payable_rent ====")
    user_input = input("Enter rent|discount (e.g. 2400|200): ")
    result = payable_rent(user_input)
    print("Payable Rent:", result)

if __name__ == "__main__":
    main()
