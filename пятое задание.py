def find_neighbours(i, j):
  
  # i - строка, j - столбец
  # i+1 - вниз, i-1 - вверх
  # j+1 - вправо, j-1 - влево

    neighbours = 0

    if j > 0: #смотрим слева
        if play_field[i][j-1] == 1:
            neighbours += 1

    if j < m-1: #смотрим справа
        if play_field[i][j+1] == 1:
            neighbours += 1

    if i > 0: #сверху
        if j > 0:
            if play_field[i-1][j-1] == 1:
                neighbours += 1

        if play_field[i-1][j] == 1:
            neighbours += 1

        if j < m-1:
            if play_field[i-1][j+1] == 1:
                neighbours += 1
    
    if i < n - 1: #снизу
        if j > 0:
            if play_field[i+1][j-1] == 1:
                neighbours += 1

        if play_field[i+1][j] == 1:
            neighbours += 1

        if j < m-1:
            if play_field[i+1][j+1] == 1:
                neighbours += 1

    return neighbours
               
n = int(input("Количество строк: "))
m = int(input("Количество столбцов: "))

play_field = []

for i in range(n):
    while True:
        row = input("Введите строку через пробел: ").split()

        if len(row) != m:
            print("Неправильная длина строки")
            continue

        correct = True

        for j in range(m):
            try:
                row[j] = int(row[j])

                if row[j] != 0 and row[j] != 1:
                    print("Введите только 0 и 1")
                    correct = False
                    break

            except ValueError:
                print("Необходимо ввести число")
                correct = False
                break

        if correct == True:
            play_field.append(row)
            break


steps = int(input("Количество тактов: "))

for step in range(steps + 1):
   
    print("Такт:", step)

    for i in range(n):
        print(play_field[i])   
    
    if step == steps:
       break

    new_field = [[0 for j in range(m)] for i in range(n)]

    for i in range(n):
        for j in range(m):
           
            neighbours = find_neighbours(i, j)

            if play_field[i][j] == 0 and neighbours == 3:
                new_field[i][j] = 1
            elif play_field[i][j] == 1 and (neighbours < 2 or neighbours > 3):  
                new_field[i][j] = 0
            else:     
                new_field[i][j] = play_field[i][j]

    play_field = new_field