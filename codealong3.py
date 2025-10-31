food_lists = [100.0, "pizza", "tacos", "sushi", "burgers"]

print(food_lists)

print(food_lists[0])
print(food_lists[1])
print(food_lists[2])
print(food_lists[3])
print(food_lists[4])

for index in range(len(food_lists)):
    print(food_lists[index])

print(len("Hello World"))

food_lists[2] = " good taco shells"

print(food_lists)