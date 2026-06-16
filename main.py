#Starting print
print("In this program I have found out the cube of a cube.")

#Define
def cube(number):
    return number*number*number

#Define
def by_three(number):
    if number%3 == 0:
        return cube(number)
    else:
        return False

num1 = int(input("Enter a number: "))
result = by_three(num1)
if result:
    print("Cube of the number is", result)
else:
    print("Cannot perform the cube")