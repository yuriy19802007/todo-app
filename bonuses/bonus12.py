from bonuses.converters import convert
from bonuses.parsers import parse

feet_inches = input("enter feet and inches: ")

f, i = parse(feet_inches)
print(f,i)
print(convert(f, i))












