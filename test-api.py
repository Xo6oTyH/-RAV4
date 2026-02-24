try:
    km = float(input("Введіть пробіг(km): "))
    l = float(input('Введіть об`єм(L): '))
    print(l / km * 100, 'літрів на сто кілометрів')
except ValueError:              #можна ще юзать exeption
    print("хуйню пиздиш")
except ZeroDivisionError:
    print("на нуль не ділять додік")
finally:
    print("кінець")