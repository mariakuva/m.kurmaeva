try:
    with open("input.txt", "r", encoding="utf-8") as infile, \
            open("output.txt", "w", encoding="utf-8") as outfile:
        result_word = ""
        for line in infile:
            if line.strip():
                result_word += line[0]
        outfile.write(result_word)
    print("Готово! Результат в файле output.txt")
except FileNotFoundError:
    print("Ошибка: файл input.txt не найден в папке с программой.")