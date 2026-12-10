try:
    with open("input.txt", "r", encoding="utf-8") as infile:
        content = infile.read()
    upper_content = content.upper()
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write(upper_content)
    print(" Результат в файле output.txt")
except FileNotFoundError:
    print("Ошибка: файл 'input.txt' не найден. Проверьте, что он лежит в той же папке, что и программа.")