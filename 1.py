def top_five_numbers():
    nums = []
    while True:
        s = input("Enter a number (empty to quit): ").strip()
        if s == "":
            break
        try:
            nums.append(float(s))
        except ValueError:
            print("Invalid input, skipped.")

    nums.sort(reverse=True)
    print("Top 5 numbers (descending):", nums[:5])

top_five_numbers()