import os
import logika

def clear():
    os.system("cls" if os.name == "nt" else "clear")


while True:
    clear()
    print("===== MENU NILAI MAHASISWA =====")
    print("1. Konversi nilai ke label")
    print("2. Konversi label ke bobot")
    print("3. Hitung total SKS")
    print("4. Hitung total nilai")
    print("5. Hitung IPS")
    print("6. Keluar")

    pilih = input("\nPilih menu: ")

    # ================= PILIHAN 1 =================
    if pilih == "1":
        nilai = int(input("\nMasukkan nilai angka: "))
        label = logika.nilai_ke_label(nilai)
        print("Label nilai:", label)
        input()

    # ================= PILIHAN 2 =================
    elif pilih == "2":
        label = input("\nMasukkan label nilai (A-E): ")
        bobot = logika.label_ke_bobot(label)
        if bobot is not None:
            print("Bobot:", bobot)
        else:
            print("Label tidak valid")
        input()

    # ================= PILIHAN 3 =================
    elif pilih == "3":
        n = int(input("\nJumlah mata kuliah: "))
        sks = []

        for i in range(n):
            sks.append(int(input(f"SKS {i+1}: ")))

        print("Total SKS:", logika.hitung_total_sks(sks))
        input()

    # ================= PILIHAN 4 =================
    elif pilih == "4":
        n = int(input("\nJumlah mata kuliah: "))
        sks = []
        bobot = []

        print("\n--- Input SKS ---")
        for i in range(n):
            sks.append(int(input(f"SKS {i+1}: ")))

        print("\n--- Input Bobot ---")
        for i in range(n):
            bobot.append(int(input(f"Bobot {i+1}: ")))

        total_nilai = logika.hitung_total_nilai(bobot, sks)
        print("\nTotal Nilai:", total_nilai)
        input()

    # ================= PILIHAN 5 =================
    elif pilih == "5":
        n = int(input("\nJumlah mata kuliah: "))
        sks = []
        bobot = []

        for i in range(n):
            sks.append(int(input(f"SKS {i+1}: ")))
            bobot.append(int(input(f"Bobot {i+1}: ")))

        total_sks = logika.hitung_total_sks(sks)
        total_nilai = logika.hitung_total_nilai(bobot, sks)
        ips = logika.hitung_ips(total_nilai, total_sks)

        print("\nTotal SKS  :", total_sks)
        print("Total Nilai:", total_nilai)
        print("IPS        :", f"{ips:.2f}")
        input()

    # ================= PILIHAN 6 =================
    elif pilih == "6":
        clear()
        print("Program selesai.")
        break

    else:
        print("Menu tidak tersedia")
        input()