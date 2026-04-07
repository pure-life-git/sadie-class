example_int = 42
example_str = "Hello, World!"
example_str_two = "This is Sadie!"
example_float = 142.45
example_bool = True
# defining our test variables, all different types

# this shows how a boolean can be used as a logical expression in
# an if statement. the end line of this for loop inverts the bool,
# so you will get the true statement first and the false statement second
for _ in range(2):
    if example_bool:
        print("It's true!")
    else:
        print("It's false")
    example_bool = not example_bool

# when adding an int and a float together, the resulting number
# will always be a float and have decimal places
print(f"{example_int} + {example_float} = {example_int + example_float}")

# a quick demonstration of string adding, or concatination
# notice how there is no space between the strings, since there
# doesn't exist one in either variable
print(example_str + example_str_two)

# we can fix the no space problem by adding our own with another
# concatination
print(example_str + " " + example_str_two)
