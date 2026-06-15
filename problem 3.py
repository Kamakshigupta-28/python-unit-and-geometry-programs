 #Write a python python program to print the are and perimeter of following geometrical shape:-
 #(a) triangle
 #(b) square
 #(c) sphere
 #(d) cone
 #(e) rectangle
# (a) Triangle
base = float(input("Enter base of triangle: "))
height = float(input("Enter height of triangle: "))
side1 = float(input("Enter side 1: "))
side2 = float(input("Enter side 2: "))
side3 = float(input("Enter side 3: "))

area_triangle = 0.5 * base * height
perimeter_triangle = side1 + side2 + side3

print("\nTriangle Area =", area_triangle)
print("Triangle Perimeter =", perimeter_triangle)


# (b) Square
side = float(input("\nEnter side of square: "))
area_square = side * side
perimeter_square = 4 * side

print("Square Area =", area_square)
print("Square Perimeter =", perimeter_square)


# (c) Sphere
radius = float(input("\nEnter radius of sphere: "))
surface_area_sphere = 4 * 3.14 * radius * radius
# Sphere has no perimeter

print("Sphere Surface Area =", surface_area_sphere)


# (d) Cone
radius = float(input("\nEnter radius of cone: "))
slant_height = float(input("Enter slant height of cone: "))

surface_area_cone = 3.14 * radius * (radius + slant_height)
# Cone has no perimeter

print("Cone Surface Area =", surface_area_cone)


# (e) Rectangle
length = float(input("\nEnter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))

area_rectangle = length * breadth
perimeter_rectangle = 2 * (length + breadth)

print("Rectangle Area =", area_rectangle)
print("Rectangle Perimeter =", perimeter_rectangle)