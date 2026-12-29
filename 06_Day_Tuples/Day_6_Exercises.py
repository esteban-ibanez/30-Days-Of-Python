empty_tuple = ()

brothers = ("Carlos", "Mateo")
sisters = ("Lucía", "Sofía")

siblings = brothers + sisters

print(len(siblings))  


parents = ("Elena", "Javier")
family_members = siblings + parents
print(family_members)


siblings = family_members[0:4]
parents = family_members[4:]

fruits = ('platano', 'pera', 'fresa')
vegetables = ('lechuga', 'tomate', 'zanahoria')
animal_products = ('pienso', 'mordedor')

food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)

food_stuff_lt = list(food_stuff_tp)

n = len(food_stuff_lt)
if n % 2 == 0:
    middle_elements = food_stuff_lt[n//2 -1 : n//2 + 1]
else:
    middle_elements = food_stuff_lt[n//2]


first_three_entries = food_stuff_lt[:3]
last_three_entries = food_stuff_lt[-3:]

del food_stuff_tp

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

print(f'Estonia es un pais nordico?: {'Estonia' in nordic_countries}')
print(f'Islandia es un pais nordico?: {'Iceland' in nordic_countries}')


