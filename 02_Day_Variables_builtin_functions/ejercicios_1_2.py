#Day 2: 30 Days of python programming
import math

first_name = 'Esteban'
last_name = 'Ibáñez'
full_name = 'Esteban Ibáñez'
country = 'España'
city = 'Sevilla'
age = '19'
year = '2026'
is_married = False
is_True = True
is_light_on = False
sport, game, food = 'gym', 'minecraf', 'hamburguesa'

print(type(last_name))
print(type(age))
print(type(is_married))
print(len(first_name))
print(max(len(first_name),len(last_name)))

num_one = 5
num_two = 4

total = num_one + num_two
print(total)

diff = num_two - num_one
print(diff)

remainder = num_two%num_one
print(remainder)

radius = 30
area_of_circle = math.pi*(radius**2)
circum_of_circle = 2*math.pi*(radius**2)

print(area_of_circle)

