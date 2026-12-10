try:
    with open("input.txt", "r", encoding="utf-8") as infile:
        data = infile.read().split()
        a = int(data[0])
        b = int(data[1])
        c = int(data[2])
        result = (a / b) + c
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write(str(result))
except ZeroDivisionError:
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write("division by 0")
except ValueError:
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write("data error")