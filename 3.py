def name_checker():
    seen = set()
    order = []  # keep insertion order for final listing

    while True:
        name = input("Enter a name (empty to quit): ").strip()
        if name == "":
            break

        if name in seen:
            print("Existing name")
        else:
            print("New name")
            seen.add(name)
            order.append(name)

    print("\nNames entered:")
    for n in order:
        print(n)

name_checker()