import os

DOSYA_ADI = "gorevler.txt"

def gorevleri_oku():
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            return [satir.strip() for satir in dosya.readlines()]
    except FileNotFoundError:
        return []

def gorevleri_kaydet(gorevler):
    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            for gorev in gorevler:
                dosya.write(gorev + "\n")
    except Exception as e:
        print("Görevler kaydedilirken bir hata oluştu:", e)

def gorevleri_listele(gorevler):
    if not gorevler:
        print("\nHiç görev yok.\n")
    else:
        print("\nMevcut Görevler:")
        for i, gorev in enumerate(gorevler, start=1):
            print(f"{i}. {gorev}")
        print()

def yeni_gorev_ekle(gorevler):
    yeni_gorev = input("Yeni görev girin: ").strip()
    if yeni_gorev == "":
        print("Boş görev eklenemez!")
    else:
        gorevler.append(yeni_gorev)
        print("Görev eklendi.")

def gorev_sil(gorevler):
    gorevleri_listele(gorevler)
    try:
        silinecek = int(input("Silinecek görev numarası: "))
        if 1 <= silinecek <= len(gorevler):
            silinen = gorevler.pop(silinecek - 1)
            print(f"'{silinen}' silindi.")
        else:
            print("Geçersiz görev numarası!")
    except ValueError:
        print("Lütfen geçerli bir sayı girin!")

def gorev_duzenle(gorevler):
    gorevleri_listele(gorevler)
    try:
        duzenlenecek = int(input("Düzenlenecek görev numarası: "))
        if 1 <= duzenlenecek <= len(gorevler):
            yeni_metin = input("Yeni görev metni: ").strip()
            if yeni_metin == "":
                print("Boş görev girilemez!")
            else:
                eski = gorevler[duzenlenecek - 1]
                gorevler[duzenlenecek - 1] = yeni_metin
                print(f"'{eski}' → '{yeni_metin}' olarak güncellendi.")
        else:
            print("Geçersiz görev numarası!")
    except ValueError:
        print("Lütfen geçerli bir sayı girin!")

def menu():
    print("\n--- Görev Yönetim Sistemi ---")
    print("1. Görevleri Listele")
    print("2. Yeni Görev Ekle")
    print("3. Görev Düzenle")
    print("4. Görev Sil")
    print("5. Çıkış")

def main():
    gorevler = gorevleri_oku()

    while True:
        menu()
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            gorevleri_listele(gorevler)
        elif secim == "2":
            yeni_gorev_ekle(gorevler)
        elif secim == "3":
            gorev_duzenle(gorevler)
        elif secim == "4":
            gorev_sil(gorevler)
        elif secim == "5":
            print("Çıkılıyor...")
            break
        else:
            print("Geçersiz seçim! Lütfen 1-5 arasında bir değer girin.")

        gorevleri_kaydet(gorevler)

if __name__ == "__main__":
    main()
