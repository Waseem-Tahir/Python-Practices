with open("server.log", "r", encoding="utf-8") as file:
    with open("errors_only.txt", "w", encoding="utf-8") as error_file:

        for line in file:
            if line.startswith("ERROR"):
                error_file.write(line)

print("Error lines successfully saved!")