try:
    with open("input.txt", "r", encoding="utf-8") as infile:
        lines = infile.readlines()
    with open("input.txt", "w", encoding="utf-8") as infile:
        for line in lines:
            if int(line.strip()) != 100:
                infile.write(line)
    print("Строки с числом 100 удалены из input.txt")
except FileNotFoundError:
    print("Ошибка: файл input.txt не найден.")
except ValueError:
    print("Ошибка: в файле есть строки, которые не являются числами.")