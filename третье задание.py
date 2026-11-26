book1 = open(r"C:\Users\Мимино\Downloads\Мастер и Маргарита.txt", encoding="utf-8").read().lower()
book2 = open(r"C:\Users\Мимино\Downloads\Древний 2 - Корпорация.txt", encoding="utf-8").read().lower()

pairs1 = [book1[k] + book1[k + 1] for k in range(len(book1) - 1)]
pairs2 = [book2[k] + book2[k + 1] for k in range(len(book2) - 1)]

rus_alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

max_diff = 0

for i in rus_alphabet:
    for j in rus_alphabet:
        pair = i + j

        count1 = pairs1.count(pair)
        count2 = pairs2.count(pair)

        freq1 = count1 / len(pairs1)
        freq2 = count2 / len(pairs2)

        diff = abs(freq1 - freq2)

        if (diff > 0):
          print(pair, format(diff, ".10f"))

        if diff > max_diff:
            max_diff = diff
    
print("Максимальная разница:", max_diff)