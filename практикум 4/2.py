try:
    with open("input.txt", "r", encoding="utf-8") as infile, \
            open("output.txt", "w", encoding="utf-8") as outfile:
        for line in infile:
            if line.startswith('A') or line.startswith('a'):
                outfile.write(line)
    print("Результат в файле output.txt")
except FileNotFoundError:
    print("Ошибка: файл input.txt не найден в папке с программой.")