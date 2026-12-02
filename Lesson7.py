# Модуль — отдельный файл формата .py, содержащий функции, переменные и т.п., используемый для решения узконаправленных задач. Модули делятся на три вида: собственные, стандартные, сторонние.
# import — оператор подключения модуля.

# Обращение к переменным модуля через указание его имени
import test261

print(test261.SURNAME, test261.NAME)

# Обращение к переменным модуля без указания его имени
# from test261 import NAME, SURNAME

# print(NAME, SURNAME)

# Импорт всех объектов модуля в программу
from test261 import *

print(NAME, SURNAME)

# Импорт стандартного модуля random
import random

print(random.randint(1, 10))

names = ["андрей", "олег", "иван", "сергей", "петр"]
print(random.choice(names))

numbers = [random.randint(-10, 10) for i in range(10)]
print(numbers)

# Импорт стандартного модуля math
import math

print(math.pi)
print(math.sqrt(25))
print(math.floor(2.6))
print(math.ceil(2.6))

# pip install /имя модуля/ — консольная команда установки модулей


# Импорт стороннего модуля
import requests

r = requests.get('https://httpbin.org/basic-auth/user/pass', auth=('user', 'pass'))
print(r.status_code)
