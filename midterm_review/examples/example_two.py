groceries = ["applesauce", "peanut butter", "sour cream", "potatoes"]
# here im making a list with a few strings in it
# these can be a mix of different variables types,
# like integers and booleans too

for item in groceries:  # here, im using a for loop to go through each iterm
    # in the grocery list and printing it out
    print(item)

groceries.append("apples")  # im adding two items to the end of our grocery list
groceries.append("honey")

# this next line creates a tuple with some of the snackable
# options on our grocery list. notice how the index 0 is our
# first item, and then we count up from there as we go along
yummy_snacks = (groceries[0], groceries[1], groceries[4])

# these two lines print our list and our tuple out
# you can tell which is which since the list has square brackets []
# surrounding it while the tuple has parentheses ()
print(f"Groceries: {groceries}")
print(f"Yummy Snacks: {yummy_snacks}")

# dont pay too much attention to the code here,
# but the output provides a good visual for the indexing
# and which items correspond to which index
print("\nIndex | Item")
print("------|----------")
for i, item in enumerate(groceries):
    print(f"{i}     | {item}")
