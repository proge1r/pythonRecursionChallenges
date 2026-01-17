# 1 Написать рекурсивную функцию нахождения наибольшего общего делителя двух целых чисел.

def get_gcd(a, b):
    if b == 0:
        return a
    return get_gcd(b, a % b)

try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    result = get_gcd(abs(num1), abs(num2))
    
    print(f"The Greatest Common Divisor of {num1} and {num2} is: {result}")
except ValueError:
    print("Error! Please enter valid integers only")




