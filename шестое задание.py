import numpy as np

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

steps = int(input("Количество тактов: "))

for step in range(steps + 1):

    print("Такт:", step)
    print(play_field)

    if step == steps:
        break
    vertical = play_field.copy() #начинаем складывать по ВЕРТИКАЛИ

    vertical[1:, :] += play_field[:-1, :] 
    vertical[:-1, :] += play_field[1:, :]

    gorizontal = vertical.copy() #начинаем складывать по ГОРИЗОНТАЛИ 
    gorizontal[:, 1:] += vertical[:, :-1]
    gorizontal[:, :-1] += vertical[:, 1:]   

    neighbours = gorizontal - play_field #вычитаем саму клетку
        
    print(gorizontal)

    new_field = np.where((play_field == 0) & (neighbours == 3),  1, play_field) #появляются новые живые клетки

    new_field = np.where((play_field == 1) & ((neighbours < 2) | (neighbours > 3)), 0, new_field) #произошли массовые смерти

    play_field = new_field