from colorama import*
import json
import os
REQ_FILE = "data/req.json"
RES_FILE = "data/res.json"

def buat_biling():
    harga = ["1 JAM 3000", "2 JAM 4000", "3 JAM 6000", "4 JAM 8000", "10 JAM 20000", "PAKET MALEM 17000"]
    print('''
┏━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃       LIST HARGA        ┃
┣━━━━━━━━━━━━━━━━━━━━━━━━━┫''')
    for i, data in enumerate(harga, start=1):
        if len(data) == 10:
            print(Fore.BLUE + f"┃[{i}] {data}           ┃")
        elif len(data) == 12:
            print(Fore.BLUE + f"┃[{i}] {data}         ┃")
        elif len(data) == 17:
            print(Fore.BLUE + f"┃[{i}] {data}    ┃")
    print(Fore.BLUE + '''┃[0] Kembali              ┃''')
    print(Fore.BLUE + '''┗━━━━━━━━━━━━━━━━━━━━━━━━━┛''')

    while True:
        try:
            pilihan = int(input("Kamu mau pilih yang mana [1/2/3/4/5/6/0] >  "))
            if 1 <= pilihan <= len(harga):
                paket = harga[pilihan-1]

                pc = input('''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  Mau main di PC mana?      ┃
┃    (contoh 1)              ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛ 
> ''')

                jam_map = {
                    1: 1, 2: 2, 3: 3, 4: 4, 5: 10, 6: 8
                }
                jam = jam_map[pilihan]

                if not os.path.exists(REQ_FILE):
                    req = []
                else:
                    with open(REQ_FILE) as f:
                        req = json.load(f)

                req.append({
                    "pc": pc,
                    "jam": jam,
                    "paket": paket
                })

                with open(REQ_FILE, "w") as f:
                    json.dump(req, f, indent=4)

                print(Fore.GREEN + "⏳ Billing dikirim, menunggu admin...")
                return

            elif pilihan == 0:
                return
            else:
                print(Fore.RED + "Masukkan angka yg valid.")
        except ValueError:
            print(Fore.RED + "Masukkan angka bukan huruf.")

def cek_respon():
    if not os.path.exists(RES_FILE):
        print("Belom ada respon admin 💔")
        input("teken [Enter] untuk kembali...")
        return

    with open(RES_FILE) as f:
        res = json.load(f)

    if not res:
        print("⏳ Belum ada respon dari admin")
        input("teken [Enter] untuk kembali...")
        return

    for r in res:
        if r["status"] == "DITOLAK":
            print(f"❌ {r['pc']} ditolak")
        elif r["status"] == "DISETUJUI":
            print(f"✅ {r['pc']} disetujui {r['jam']} jam")
            
    input("tekan [Enter] untuk kembali...")
    with open(RES_FILE, "w") as f:
        json.dump([], f, indent=4)



