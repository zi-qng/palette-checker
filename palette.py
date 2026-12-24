import requests


def get_palette(hex_code, mode, count):
    response = requests.get(
        "https://www.thecolorapi.com/scheme",
        params={"hex": hex_code, "mode": mode, "count": count},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    colours = []
    for colour in data["colors"]:
        colours.append(colour["hex"]["value"])
    return colours

def brightness(hex_code):
    hex_code = hex_code.strip("#")
    channels = []
    for i in (0, 2, 4):
        value = int(hex_code[i:i + 2], 16) / 255
        if value <= 0.04045:
            value = value / 12.92
        else:
            value = ((value + 0.055) / 1.055) ** 2.4
        channels.append(value)
    red, green, blue = channels
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue

def contrast(colour1, colour2):
    a = brightness(colour1)
    b = brightness(colour2)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


MODES = {
    "1": ("monochrome", "One colour, lighter to darker. Calm and clean, hard to get wrong."),
    "2": ("analogic", "Neighbours on the colour wheel, like purple, pink and red. Soft and blended."),
    "3": ("complement", "Built around the opposite colour on the wheel, like purple and green. Bold."),
    "4": ("triad", "Three colours spaced evenly around the wheel. Bright and playful."),
    "5": ("quad", "Four colours spaced around the wheel. The most variety, the hardest to balance."),
}


def swatch(hex_code):
    """A block of colour to print in the terminal."""
    hex_code = hex_code.strip("#")
    red = int(hex_code[0:2], 16)
    green = int(hex_code[2:4], 16)
    blue = int(hex_code[4:6], 16)
    return f"\033[48;2;{red};{green};{blue}m      \033[0m"


def is_hex(text):
    """True if text is 6 characters, all from 0-9 and A-F."""
    if len(text) != 6:
        return False
    for character in text:
        if character not in "0123456789ABCDEF":
            return False
    return True


print("\n🎨 POSTER COLOUR CHECKER\n")

base = input("Your colour's hex code (like 7B2D8E): ").strip().strip("#").upper()
while not is_hex(base):
    print("That needs 6 characters, using only 0-9 and A-F.")
    base = input("Try again: ").strip().strip("#").upper()

print("\nWhat kind of palette do you want?\n")
for number, (name, meaning) in MODES.items():
    print(f"  {number}. {name}")
    print(f"     {meaning}")

choice = input("\nType a number from 1 to 5: ").strip()
while choice not in MODES:
    choice = input("Please type 1, 2, 3, 4 or 5: ").strip()

mode = MODES[choice][0]
palette = get_palette(base, mode, 5)

print("\nYOUR COLOUR\n")
print(swatch(base), "#" + base)

print(f"\nYOUR {mode.upper()} PALETTE\n")
for colour in palette:
    print(swatch(colour), colour)

colours = []
for colour in ["#" + base] + palette + ["#FFFFFF", "#000000"]:
    if colour not in colours:
        colours.append(colour)

any_text = []
big_only = []

for i in range(len(colours)):
    for j in range(i + 1, len(colours)):
        ratio = contrast(colours[i], colours[j])
        line = f"{swatch(colours[i])}{swatch(colours[j])} {colours[i]} + {colours[j]}  ({ratio:.1f})"
        if ratio >= 4.5:
            any_text.append(line)
        elif ratio >= 3:
            big_only.append(line)

print("\n✅ READABLE FOR ANY TEXT\n")
for line in any_text:
    print(line)

if big_only:
    print("\n🟡 BIG TITLES ONLY\n")
    for line in big_only:
        print(line)