def toplama(x, y):
    return x + y

def cikarma(x, y):
    return x - y

def carpma(x, y):
    return x * y

def bolme(x, y):
    if y == 0:
        return "Hata: Sıfıra bölme yapılamaz!"
    return x / y

def hesap_makinesi():
    print("┌─────────────────────────────┐")
    print("│     Basit Hesap Makinesi    │")
    print("└─────────────────────────────┘")
    print("İşlemler:")
    print("  1 → Toplama")
    print("  2 → Çıkarma")
    print("  3 → Çarpma")
    print("  4 → Bölme")
    print("  q → Çıkış")
    print("-" * 30)

    while True:
        secim = input("\nYapmak istediğiniz işlemi seçin (1/2/3/4/q): ").strip().lower()

        if secim == 'q':
            print("\nHesap makinesinden çıkılıyor... 👋")
            break

        if secim not in ['1', '2', '3', '4']:
            print("Geçersiz seçim! Lütfen 1-4 arası bir sayı veya 'q' girin.")
            continue

        try:
            sayi1 = float(input("Birinci sayıyı girin: "))
            sayi2 = float(input("İkinci sayıyı girin: "))
        except ValueError:
            print("Hata: Lütfen geçerli bir sayı girin!")
            continue

        print("-" * 30)

        if secim == '1':
            print(f"{sayi1} + {sayi2} = {toplama(sayi1, sayi2)}")
        elif secim == '2':
            print(f"{sayi1} - {sayi2} = {cikarma(sayi1, sayi2)}")
        elif secim == '3':
            print(f"{sayi1} × {sayi2} = {carpma(sayi1, sayi2)}")
        elif secim == '4':
            sonuc = bolme(sayi1, sayi2)
            print(f"{sayi1} ÷ {sayi2} = {sonuc}")

        print("-" * 30)

# Programı başlat
if __name__ == "__main__":
    hesap_makinesi()
