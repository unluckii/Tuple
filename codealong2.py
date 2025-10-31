red_primary = 240
green_primary = 100
blue_primary = 70
square_color = (red_primary, green_primary, blue_primary)

for primary in square_color:
    print(f"The next primary value is: {primary}")

for idx, primary in enumerate(square_color):
    primary_name = ""
    if idx == 0:
        primary_name = "Red"
    elif primary == 1:
        primary_name = "Green"
    else:
        primary_name = "Blue"

    print(f"The new primary color is: {primary}")




