## set
# students = [
#     {"name": "Harry", "house": "Gryffindor"},
#     {"name": "Hermione", "house": "Gryffindor"},
#     {"name": "Draco", "house": "Slytherin"},
#     {"name": "Padma", "house": "Ravenclaw"},
# ]

# houses = set()
# for student in students:
#     houses.add(student["house"])

# for house in sorted(houses):
#     print(house)

## global
# def main():
#     global balance
#     balance = 0
#     print("Balance:", balance)
#     deposit(100)
#     withdraw(50)
#     print("Balance:", balance)

# def deposit(n):
#     global balance
#     balance += n

# def withdraw(n):
#     global balance
#     balance -= n

# if __name__ =="__main__":
#     main()
#####
# class Account:
#     def __init__(self):
#         self._balance = 0

#     @property  
#     def balance(self):
#         return self._balance

#     def deposit(self, n):
#         self._balance += n

#     def withdraw(self, n):
#         self._balance -= n

# def main():
#     account = Account()
#     print("Balance:", account.balance)
#     account.deposit(100)
#     account.withdraw(50)
#     print("Balance:", account.balance)

# if __name__ == "__main__":
#     main()

## constants
# MEOWS = 3

# for _ in range(MEOWS):
#     print("meow")

# class Cat:
#     MEOWS = 3

#     def meow(self):
#         for _ in range(Cat.MEOWS):
#             print("meow")

# cat = Cat()
# cat.meow()

## type hints: Mypy
# def meow(n: int) -> str:
#     return "meow\n" * n

# number: int = int(input("Number: "))
# meows: str = meow(number)
# print(meows, end="")

##doc strings
# def meow(n: int) -> str:
#     """
#     Meow n times.
    
#     :param n: The number of times to meow.
#     :type n: int
#     :raises TypeError: If n is not an integer.
#     :return: A string of n meows, one per line.
#     :rtype: str
#     """
#     return "meow\n" * n

# number: int = int(input("Number: "))
# meows: str = meow(number)
# print(meows, end="")

# import sys

# if len(sys.argv) == 1:
#     print("meow")
# elif len(sys.argv) == 3 and sys.argv[1] == "-n":
#     n = int(sys.argv[2])
#     for _ in range(n):
#         print("meow")
# else:
#     print("usage: etc.py")

##argparse
# import argparse

# parser = argparse.ArgumentParser(description="Meow like a cat.")
# parser.add_argument("-n", default=1, type=int, help="Number of times to meow")
# args = parser.parse_args() 

# for _ in range(int(args.n)):
#     print("meow")

##unpacking
# def total(galleons, sickles, knuts):
#     return(galleons * 17 + sickles) * 29 + knuts

# #list unpacking
# # coins = [100, 50, 25]
# # print(total(*coins), "Knuts")

# #dict unpacking
# coins = {"galleons": 100, "sickles": 50, "knuts": 25}
# print(total(**coins), "Knuts")

# def f(*args, **kwargs):
#     # print("Positional arguments:", args)
#     print("Named arguments:", kwargs)

# # f(100, 50, 25)
# f(galleons=100, sickles=50, knuts=25)

##map
# def main():
#     yell("This is CS50")

# def yell(phrase):
#     print(phrase.upper())

# def main():
#     yell("This", "is", "CS50")

# def yell(*words):
#     uppercased = map(str.upper, words)
#     print(*uppercased)


# if __name__ == "__main__":
#     main()

## list comprehensions
# def main():
#     yell("This", "is", "CS50")

# def yell(*words):
#     uppercased = [word.upper() for word in words]
#     print(*uppercased)


# if __name__ == "__main__":
#     main()

# students = [
#     {"name": "Harry", "house": "Gryffindor"},
#     {"name": "Hermione", "house": "Gryffindor"},
#     {"name": "Draco", "house": "Slytherin"},
#     {"name": "Padma", "house": "Ravenclaw"},
# ]

# gryffindors = [
#     student["name"] for student in students if student["house"] == "Gryffindor"
# ]

# for gryffindor in sorted(gryffindors):
#     print(gryffindor)

##filters
# students = [
#     {"name": "Harry", "house": "Gryffindor"},
#     {"name": "Hermione", "house": "Gryffindor"},
#     {"name": "Draco", "house": "Slytherin"},
#     {"name": "Padma", "house": "Ravenclaw"},
# ]

# def is_gryffindor(student):
#     return student["house"] == "Gryffindor"

# gryffindors = filter(is_gryffindor, students)

# for gryffindor in sorted(gryffindors):
#     print(gryffindor["name"])

## dict comprehensions
# students = ["Harry", "Hermione", "Ron"]

# gryffindors = [{"name": student, "house": "Gryffindor"} for student in students]

# print(gryffindors)

## enumerate
# students = ["Harry", "Hermione", "Ron"]

# for i, student in enumerate(students):
#     print(i + 1, student)

## generators
# def main():
#     n = int(input("What's n? "))
#     for s in sheep(n):
#         print(s)

# def sheep(n):
#     flock = []
#     for i in range(n):
#         flock.append("🐑" * i)
#     return flock

# if __name__ == "__main__":
#     main()

## yield & iterators
# def main():
#     n = int(input("What's n? "))
#     for s in sheep(n):
#         print(s)

# def sheep(n):
#     for i in range(n):
#         yield "🐑" * i


# if __name__ == "__main__":
#     main()

## Text to Speech
import pyttsx3
import cowsay

engine = pyttsx3.init()
this = input("What is this? ")
cowsay.cow(this)
engine.say(this)
engine.runAndWait()
