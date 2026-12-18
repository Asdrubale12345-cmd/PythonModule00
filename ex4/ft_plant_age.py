def ft_plant_age() -> None:
    check = input("Enter plant age in days: ")
    if (int(check) > 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")