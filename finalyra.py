
import random
import inspect


print("НАЗВА МОДУЛЯ:")
print(random.__name__)


print("\nОПИС МОДУЛЯ:")
print(random.__doc__)

print("\nШЛЯХ ДО МОДУЛЯ:")
print(random.__file__)


print("\nУСІ АТРИБУТИ МОДУЛЯ:")
print(dir(random))


print("\nПУБЛІЧНІ АТРИБУТИ:")
for name in dir(random):
    if not name.startswith("_"):
        print(name)

print("\nФУНКЦІЇ МОДУЛЯ:")
for name, obj in inspect.getmembers(random, inspect.isroutine):
    if not name.startswith("_"):
        print(name)

print("\nІНФОРМАЦІЯ ПРО ФУНКЦІЇ:")
for name, obj in inspect.getmembers(random, inspect.isroutine):
    if not name.startswith("_"):
        print("\nНазва:", name)
        print("Опис:", inspect.getdoc(obj))
        try:
            print("Параметри:", inspect.signature(obj))
        except (ValueError, TypeError):
            print("Параметри невідомі")


print("\nКЛАСИ МОДУЛЯ:")
for name, obj in inspect.getmembers(random, inspect.isclass):
    if obj.__module__ == "random":
        print(name)


print("\nМЕТОДИ КЛАСУ Random:")
for name, obj in inspect.getmembers(random.Random, inspect.isfunction):
    print(name)

print("\nКОНСТАНТИ МОДУЛЯ:")
for name, obj in inspect.getmembers(random):
    if name.isupper():
        print(name, "=", obj)


print("\nПЕРЕВІРКА ФУНКЦІЙ:")
print("randint:", hasattr(random, "randint"))
print("choice:", hasattr(random, "choice"))
print("shuffle:", hasattr(random, "shuffle"))
print("random:", hasattr(random, "random"))


print("\nПРИКЛАДИ ВИКОРИСТАННЯ:")

print("Випадкове число:", random.randint(1, 100))
print("Випадкове дробове число:", random.random())
print("Випадковий елемент:", random.choice(["Python", "Java", "C++"]))








numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("Перемішаний список:", numbers)

print("Випадкові 3 елементи:", random.sample(numbers, 3))
