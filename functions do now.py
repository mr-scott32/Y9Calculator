def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    else:
        return ('Cannot compute, user needs an upgrade.')

print('--------------Calculator----------------')
num_1 = int(input('Enter first number: '))
user_op = input('Enter operator (+ - * /): ')
num_2 = int(input('Enter second:'))


result = calculator(num_1, num_2, user_op)
print(result)
