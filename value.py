my_dict = {}

my_dict = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

my_dict = {'name': 'harshit', 1: [2, 4, 3]}
my_dict = {'name': 'harshit', 'age': 11}

print(my_dict['name'])
print(my_dict.get('age'))

my_dict['age'] = 11
print(my_dict)

my_dict['address'] = "Vadodara, India"
print("Address :", my_dict.get('address'))

my_dict.clear()
print(my_dict)