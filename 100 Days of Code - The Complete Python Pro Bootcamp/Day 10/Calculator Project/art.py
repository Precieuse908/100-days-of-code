logo = r"""
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""
def validate(num):
    while True:
        try:
            float(num)
            break
        except ValueError:
            print('Please enter a valid number')
            num= input('Try again: ')

    return float(num)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2


operations = ['+', '-', '*', '/']
calculator = {'+': add, '-': subtract, '*': multiply, '/': divide}

print(logo)
num_1 = validate(input('What is the first number: '))

# operation = input('+ \n- \n* \n/ \nPick an operation: ')
# while operation not in operations:
#     operation = input('Please enter a valid operation: ')
#
# num_2 = validate(input('What is the next number: '))

while True:
    operation = input('+ \n- \n* \n/ \nPick an operation: ')
    while operation not in operations:
        operation = input('Please enter a valid operation: ')

    num_2 = validate(input('What is the next number: '))
    result = calculator[operation](num_1, num_2)
    print(result)

    next_op = input(f"Type 'y' if you want to continue calculating with {result}, type 'n' to start a new calculation, or type 's' to stop: ").lower()

    while next_op not in ['y', 'n', 's']:
        print('Please enter a valid option: ')
        next_op = input(f"Type 'y' if you want to continue calculating with {result}, type 'n' to start a new calculation, or type 's' to stop: ").lower()

    if next_op == 'y':
        num_1 = result
        continue

    elif next_op == 'n':
        print('\n'*30)
        num_1 = validate(input('What is the first number: '))
        continue
    else:
        print('Thank you for your time!')
        break



