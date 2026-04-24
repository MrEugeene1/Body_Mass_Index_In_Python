def ft_and_inch_to_m(ft, inch = 0.0):
    """Convert height from feet and inches to meters."""
    return ft * 0.3048 + inch * 0.0254


def lb_to_kg(lb):
    """Convert weight from pounds to kilograms."""
    return lb * 0.4535923


def bmi(weight, height):
    """Calculate Body Mass Index (BMI) using metric units.

    Returns None when values are outside reasonable human ranges.
    """
    if height < 1.0 or height > 2.5 or weight < 20 or weight > 200:
        return None

    return weight / height ** 2


# Example usage: 176 lb and 5 ft 7 in converted to metric before BMI calculation.
print(bmi(weight = lb_to_kg(176), height = ft_and_inch_to_m(5, 7)))

