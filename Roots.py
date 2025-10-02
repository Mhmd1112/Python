
def roots(a, b, c):
    d = b**2 - 4*a*c
    if d < 0:
        return "No real roots"
    elif d == 0:
        return -b / (2 * a)
    else:
        root1 = (-b + d**0.5) / (2 * a)
        root2 = (-b - d**0.5) / (2 * a)
        return root1, root2
y = input("Enter the coefficients a, b, c separated by space: ")
a, b, c = map(float, y.split())
result = roots(a, b, c)
print("Roots of the equation are:", result)