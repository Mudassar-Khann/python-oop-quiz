import random
quiz_q = {
         "Everything in Python is an object.": True,
         "A class is a blueprint for creating objects.": True,
         "Objects can exist without being created from a class.": False,
         "We must always define a constructor (__init__) in a class.": False,
         "The __init__ method is called automatically when creating an object.": True,
         "self must always be written as 'self'.": False,  # it's a convention
         "Attributes created with self belong to the object.": True,
         "Parameters inside __init__ become attributes automatically.": False,
         "We can create multiple objects from the same class.": True,
         "Changing one object's attributes changes all objects.": False,
         "Methods are functions defined inside a class.": True,
         "Constructors can return values.": False,
         "We can have default values for constructor parameters.": True,
         "A class can have multiple constructors in Python.": False, # only one __init__
         "We can assign attributes to objects even outside __init__.": True,
         "Attributes and parameters must always have the same name.": False,
         "An object can have attributes that other objects of the same class don’t.": True,
         "The 'self' parameter refers to the current object.": True,
         "If we don’t write a constructor, Python gives a default empty one.": True,
         "Methods inside a class must take self as the first parameter.": True,
         "We can delete attributes from an object using del.": True,
         "A class can contain both attributes and methods.": True,
         "Class attributes belong to all objects, not just one.": True,
         "Instance attributes (self.something) are unique for each object.": True,
         "self is a Python keyword like def or class.": False,
         "We can create objects without assigning them to variables.": True,
         "Objects can be used inside conditional statements.": True,
         "We can write methods in one class that return objects of another class.": True,
         "Methods and functions are completely the same in Python.": False,
         "A constructor must always have parameters.": False,
      }
# question = random.choice(list(quiz))
# answer = quiz[question]

# print(question, answer)