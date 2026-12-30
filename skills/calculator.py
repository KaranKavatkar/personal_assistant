# import re

# def safe_calculate(expression):
#     match = re.match(r'^\s*(-?\d+\.?\d*)\s*([+\-*/])\s*(-?\d+\.?\d*)\s*$', expression)
#     if not match:
#         return None
#     num1, operator, num2 = match.groups()
#     num1, num2 = float(num1), float(num2)
#     if operator == "+":
#         result = num1 + num2
#     elif operator == "-":
#         result = num1 - num2
#     elif operator == "*":
#         result = num1 * num2
#     elif operator == "/":
#         if num2 == 0:
#             return "Error: division by zero"
#         result = num1 / num2
#     return int(result) if result == int(result) else result

import re

PATTERN = r"^\s*(-?\d+\.?\d*)\s*([+\-*/])\s*(-?\d+\.?\d*)\s*$"


def safe_calculate(expression):
    match = re.match(PATTERN, expression)
    if not match:
        return None
    a, op, b = float(match[1]), match[2], float(match[3])
    if op == "/" and b == 0:
        return "Error: division by zero"
    result = a + b if op == "+" else a - b if op == "-" else a * b if op == "*" else a / b
    return int(result) if result == int(result) else result

