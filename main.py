from src.user_interaction import multiple_country_mode, single_country_mode

if __name__ == "__main__":
    print("Приветствуем вас!")
    print("Начинаем работу!")
    while True:
        print("Введите режим работы: 1 - одна страна, 2 - несколько")
        mode = input()
        if mode == "1":
            single_country_mode()
            break
        elif mode == "2":
            multiple_country_mode()
            break
    print("Заканчиваю работу")
