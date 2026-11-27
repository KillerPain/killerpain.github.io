try:
    age = int(input("Сколько вам лет? "))
    print("В следующем году вам будет", age + 1)
except ValueError:
    print("нужно ввести число")