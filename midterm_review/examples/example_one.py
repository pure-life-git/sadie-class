i = 0  # Since i is declared outside a function it is considered a
# global variable that can be accessed anywhere


def set_i(number):
    i = number  # This i is declared inside this function, meaning
    # its value only persists inside of this function
    # any changes we make to this i have no affect
    # on global i


def set_global_i(number):
    global i  # here we tell the code we want to use the global i

    i = number  # now changes we make to i even inside this function
    # will affect the global variable i


print(f"Initial i value: {i}")
set_i(2)
print(f"i After Non-Global Set: {i}")
set_global_i(2)
print(f"i After Global Set: {i}")
