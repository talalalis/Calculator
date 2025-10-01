num1=input('Please enter the first number: ')
operator=input('Enter Operator, eg. +, -, *, / : ')
num2=input('Please enter the second number: ')

num1=float(num1)
num2=float(num2)

if operator=='+':
    output=num1+num2
    print(output)
elif operator=='-':
    output=num1-num2
    print(output)
elif operator=='*':
    output=num1*num2
    print(output)
elif operator=='/':
    if num2==0:
        print('Error! Division by zero.')
    else:
        output=num1/num2
        print(output)