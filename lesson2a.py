# A list is mutable and it is represented using square brackets []

cars=["Honda","Surf","Mazda","BMW","Subaru","Ferrari","Toyota"]
print(cars)

# accessing a single item on the list

print(cars[2])

print(cars[6])

# slicing
print(cars[1:4])

print(cars[4:7])

print(cars[1:])


# adding an item to a list
cars.append("Range Rover")
print(cars)

# inserting items in a list
cars.insert(2,"Nissan")
print(cars)