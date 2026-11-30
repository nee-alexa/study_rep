import numpy as np

#нужные команды - np.array(), np.zeros(), np.zeros_like(), np.sum(), np.pad(), np.where(), shape
def find_neighbours(i, j):
  
  # i - строка, j - столбец
  # i+1 - вниз, i-1 - вверх
  # j+1 - вправо, j-1 - влево

    neighbours = 0

    area = padded[i:i+3, j:j+3]
    neighbours = np.sum(area) - play_field[i, j]

    return neighbours
               
n = int(input("Количество строк: "))
m = int(input("Количество столбцов: "))

play_field = np.zeros((n, m), dtype=int)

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
            play_field[i] = row
            break

print(play_field)

steps = int(input("Количество тактов: "))

for step in range(steps + 1):
   
    print("Такт:", step)
    print(play_field)   
    
    if step == steps:
       break

    padded = np.pad(play_field, 1)
    new_field = np.zeros_like(play_field)

    for i in range(n):
        for j in range(m):
           
            neighbours = find_neighbours(i, j)

            if play_field[i, j] == 0 and neighbours == 3:
                new_field[i, j] = 1
            elif play_field[i, j] == 1 and (neighbours < 2 or neighbours > 3):  
                new_field[i, j] = 0
            else:     
                new_field[i, j] = play_field[i, j]

    play_field = new_field