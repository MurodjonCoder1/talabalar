talabalar = {}
fanlar = {}

while True:
    print("1. Talabalarni ko'rish")
    print("2. Talaba qo'shish")
    print("3. Talabani qidirish")
    print("4. Talaba ma'lumotini o'zgartirish")
    print("5. Talabani o'chirish")
    print("6. Statistikalar")
    print("7. Fanlar bilan ishlash")
    print("8. Chiqish")

    tanlov = input("Tanlovingizni kiriting: ")

    if tanlov == "1":
        if talabalar:
            for ism, info in talabalar.items():
                print(f"Ism: {ism}, Yosh: {info['yosh']}, Ball: {info['ball']}")
        else:
            print("Hozircha talabalar yo'q.")

    elif tanlov == "2":
        ism = input("Talaba ismini kiriting: ")
        yosh = int(input("Yoshini kiriting: "))
        ball = int(input("Ballini kiriting: "))
        talabalar[ism] = {"yosh": yosh, "ball": ball}
        print(f"{ism} qo'shildi.")

    elif tanlov == "3":
        ism = input("Qidirilayotgan talaba ismi: ")
        if ism in talabalar:
            print(f"Topildi: {ism}, {talabalar[ism]}")
        else:
            print("Bunday talaba yo'q.")

    elif tanlov == "4":
        ism = input("O'zgartiriladigan talaba ismi: ")
        if ism in talabalar:
            yosh = int(input("Yangi yosh: "))
            ball = int(input("Yangi ball: "))
            talabalar[ism] = {"yosh": yosh, "ball": ball}
            print(f"{ism} ma'lumotlari yangilandi.")
        else:
            print("Bunday talaba yo'q.")

    elif tanlov == "5":
        ism = input("O'chiriladigan talaba ismi: ")
        if ism in talabalar:
            del talabalar[ism]
            print(f"{ism} o'chirildi.")
        else:
            print("Bunday talaba yo'q.")

    elif tanlov == "6":
        if talabalar:
            ballar = [info['ball'] for info in talabalar.values()]
            
            yigindi = 0
            for b in ballar:
                yigindi += b
            ortacha = yigindi / len(ballar)

            eng_katta = ballar[0]
            eng_kichik = ballar[0]
            for b in ballar:
                if b > eng_katta:
                    eng_katta = b
                if b < eng_kichik:
                    eng_kichik = b

            print("Umumiy talabalar soni:", len(talabalar))
            print("O'rtacha ball:", ortacha)
            print("Eng yuqori ball:", eng_katta)
            print("Eng past ball:", eng_kichik)
        else:
            print("Statistika uchun ma'lumot yo'q.")

    elif tanlov == "7":
        print("Fanlar ro'yxati:", fanlar)
        fan = input("Fan nomini kiriting: ")
        if fan not in fanlar:
            fanlar[fan] = []
        ism = input("Talaba ismini kiriting: ")
        if ism in talabalar:
            fanlar[fan].append(ism)
            print(f"{ism} {fan} faniga qo'shildi.")
        else:
            print("Bunday talaba yo'q.")

    elif tanlov == "8":
        print("Dastur tugadi.")
        break

    else:
        print("Noto'g'ri tanlov!")
# talabalar
