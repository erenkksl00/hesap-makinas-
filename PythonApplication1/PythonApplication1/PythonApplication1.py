def topla(a, b):
    return a + b

def cikar(a, b):
    return a - b

def carp(a, b):
    return a * b

def bol(a, b):
    if b == 0:
        return "Hata: Sıfıra bölme yapılamaz!"
    return a / b

def hesap_makinesi():
    print("=" * 30)
    print("   🧮 Python Hesap Makinesi")
    print("=" * 30)

    while True:
        print("\nİşlemler:")
        print("  1. Toplama  (+)")
        print("  2. Çıkarma  (-)")
        print("  3. Çarpma   (*)")
        print("  4. Bölme    (/)")
        print("  5. Çıkış")
        print("-" * 30)

        secim = input("Bir işlem seçin (1-5): ")

        if secim == "5":
            print("\nGüle güle! 👋")
            break

        if secim not in ["1", "2", "3", "4"]:
            print("Geçersiz seçim! Lütfen 1-5 arasında bir sayı girin.")
            continue

        try:
            sayi1 = float(input("Birinci sayıyı girin: "))
            sayi2 = float(input("İkinci sayıyı girin: "))
        except ValueError:
            print("Hata: Lütfen geçerli bir sayı girin.")
            continue

        if secim == "1":
            sonuc = topla(sayi1, sayi2)
            islem = "+"
        elif secim == "2":
            sonuc = cikar(sayi1, sayi2)
            islem = "-"
        elif secim == "3":
            sonuc = carp(sayi1, sayi2)
            islem = "*"
        elif secim == "4":
            sonuc = bol(sayi1, sayi2)
            islem = "/"

        print(f"\nSonuç: {sayi1} {islem} {sayi2} = {sonuc}")

if __name__ == "__main__":
    hesap_makinesi()
