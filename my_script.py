#!/usr/bin/env python3
"""Temperature converter: Celsius to Fahrenheit."""


def celsius_to_fahrenheit(celsius):
    # simple formula
    return (celsius * 9 / 5) + 32


def main():
    # example conversion
    c = 0
    f = celsius_to_fahrenheit(c)
    print(f"{c} C = {f:.1f} F")


if __name__ == "__main__":
    main()
