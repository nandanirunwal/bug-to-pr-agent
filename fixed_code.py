a = 10
b = 0

try:
    result = a / b
except ZeroDivisionError:
    result = None  # Handle division by zero gracefully

print(result)