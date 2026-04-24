# BMI Calculator

This project is a small Python program that calculates Body Mass Index, or BMI.
It takes a person's weight and height, converts them to metric units, and prints the BMI value.

## What the Program Does

The script in [BMI.py](BMI.py) has three simple parts:

1. It converts height from feet and inches to meters.
2. It converts weight from pounds to kilograms.
3. It calculates BMI with the standard formula:

   BMI = weight / height^2

If the input values are outside a reasonable range, the function returns `None`.

## Functions

### `ft_and_inch_to_m(ft, inch=0.0)`

Converts height from feet and inches into meters.

### `lb_to_kg(lb)`

Converts weight from pounds into kilograms.

### `bmi(weight, height)`

Calculates BMI using metric values.

The function expects:

- `weight` in kilograms
- `height` in meters

## Example

The example at the bottom of the file uses:

- `176` pounds
- `5` feet `7` inches

It converts those values, then prints the BMI result.

## How To Run

Run the file from the project folder:

```bash
python BMI.py
```

## Notes

- BMI is only a rough health indicator.
- It does not replace medical advice.
- The function includes basic range checks to avoid unrealistic inputs.

## Summary

This program is a simple example of:

- using functions
- converting units
- doing a basic calculation
- printing a result in Python
