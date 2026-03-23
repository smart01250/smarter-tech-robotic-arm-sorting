def sort(width, height, length, mass):
    volume = width * height * length
    is_bulky = volume >= 1_000_000 or max(width, height, length) >= 150
    is_heavy = mass >= 20

    if is_bulky and is_heavy:
        return "REJECTED"
    if is_bulky or is_heavy:
        return "SPECIAL"
    return "STANDARD"

if __name__ == "__main__":
    # STANDARD
    print(sort(10, 10, 10, 5))

    # SPECIAL
    print(sort(200, 10, 10, 5))

    # SPECIAL
    print(sort(10, 10, 10, 25))

    # REJECTED
    print(sort(200, 200, 200, 25))
