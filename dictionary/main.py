talabalar = {
    "Ali": 85,
    "Vali": 90,
    "Hasan": 78,
    "Husan": 88,
    "Olim": 92
}

kalit = input("Qaysi talabaning bahosini bilmoqchisiz: ")
print("Qiymat:", talabalar.get(kalit))

ochirish = input("O'chirmoqchi bo'lgan kalitni kiriting: ")
talabalar.pop(ochirish, None)

print("Kalitlar:", talabalar.keys())
print("Qiymatlar:", talabalar.values())

print("Dictionary elementlari:")
for kalit, qiymat in talabalar.items():
    print(kalit, ":", qiymat)