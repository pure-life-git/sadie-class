# CMSI 1010 Final Review

## Dictionaries

Dictionaries are a data structure made up of a set of keys and values. Keys must be unique, while the values can be anything.

```python
# this is a valid dictionary
one_dict = {'one': 'uno', 'two': 'dos'}
# this is not a valid dictionary, since
# 'one' is used as a key twice
two_dict = {'one': 'uno', 'one': 'dos'}
```

To access a value of a dictionary, simply use its key.

```python
test = {
  'one': 'uno',
  'two': 'dos',
  'three': 'tres'
}

value = test['two']
print(value)
# this will print 'dos' since it's
# the value of the 'two' key
```

You can change the values for keys, but you cannot change the keys.

```python
# this will change the value for the 'two'
# key to the value 'four'
test['two'] = 'four'
```

You can check if a key is in a dictionary with the `in` operator.

```python
if 'one' in test:
  # this will evaluate to True since
  # 'one' is a key in the test dictionary
```

## Recursion

A recursive function is one that handles repetition by calling itself over and over until a goal, or base case, is evaluated as true. A boiler plate function is below as an example. I'm gonna use the example of counting how many ears a number of rabbits have because it's the example I was given in high school. It requires changing how you think a little bit. If you were thinking iteratively, like a for loop, you'd do something like this:

```python
num_bunnies = 4
num_ears = 0
for _ in range(num_bunnies):
  num_ears += 2
print(num_ears)
```

This repeats 4 time and adds 2 to the total number of ears 4 times, resulting in 8, which is the correct number. Now to do it recursively would be like this:

```python
def count_ears(num_bunnies):
  if(num_bunnies == 1):
    return 2
  else:
    return(count_ears(num_bunnies-1)+2)

print(count_ears(4))
```

This will also print 8. Say you have 4 bunnies, and you want to count how many ears total they have. Well you know 1 bunny has 2 ears, so by extension 4 bunnies have the same amount of ears as 3 bunnies + 2. And 3 bunnies have the same number of ears as 2 bunnies +2. And 2 bunnies have the same number of ears as 1 bunny + 2. And 1 bunny has 2 ears. So it ends up being 2 + 2 + 2 + 2 which is 8. I fucking despise recursion, but it can be useful in some situations, specifically when looping through large datasets.

## Classes and Objects

An object is an instance of a class. So if a dog was a class, then a chihuahua or pug would be an object, or instance, of that class with specific attributes. These attributes are defined in the classes `__init__` function, detailed below.

```python
class Dog():
  def __init__(self, name, breed, weight):
    self.name = name
    self.breed = breed
    self.weight = weight
```

This `__init__` function defines various attributes of the class that are passed to it upon creation. To make our dogs, you'd create the following objects with the `Dog` class:

```python
flora = Dog('Flora', 'Mix', 20)
river = Dog('River', 'Chihuahua', 10)
```

The methods to access these attributes differs depending whether you're interacting within the class or with an object. Inside the class, you can access attributes using `self.attribute`. When interacting with the object, use `object.attribute`. Example:

```python
class Dog():
  def __init__(self, name, breed, weight):
    self.name = name
    self.breed = breed
    self.weight = weight

  def change_breed(new_breed):
    self.breed = new_breed

river = Dog('River', 'Chihuahua', 10)
# This will print the breed attribute, 'Chihuahua'
print(river.breed)
```

You can also make subclasses which inherit methods from their parent classes. Example:

```python
class Animal():
  def __init__(self, name, weight)
    self.name = name
    self.weight = weight

class Dog(Animal):
  def sound(self):
    return 'Woof!'

class Cat(Animal):
  def sound(self):
    return 'Meow!'
```

These `Dog`` and `Cat`` subclasses will inherit the `name`` and `weight`` attributes from the `Animal``superclass but will have individual`sound()`functions for each type of`Animal`
