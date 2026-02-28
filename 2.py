def month_to_season():
    seasons = ("winter", "spring", "summer", "autumn")  # order matters
    try:
        m = int(input("Enter month number (1-12): ").strip())
    except ValueError:
        print("Invalid month.")
        return

    if not 1 <= m <= 12:
        print("Month must be 1..12")
        return

    # Dec (12) is first month of winter, so shift by 1 month
    index = (m % 12) // 3  # 12->0, 1->0,2->0, 3->1,4->1,5->1, ...
    print("Season:", seasons[index])

month_to_season()