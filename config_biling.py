import json
import os
from colorama import Fore, Style

PC_FILE = "data/pc.json"
REQ_FILE = "data/req.json"
RES_FILE = "data/res.json"


def load(file):
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return [] if "req" in file or "res" in file else {}


def save(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


def create():
    pc = input(Fore.CYAN + '''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  PC berapa? (contoh PC-1)  ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
🢂 ''' + Style.RESET_ALL)

    jam = input(Fore.CYAN + '''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃     Biling berapa jam?     ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
🢂 ''' + Style.RESET_ALL)

    if not jam.isdigit():
        print(Fore.RED + "❌ Jam harus berupa angka!")
        return

    jam = int(jam)

    req = load(REQ_FILE)
    req.append({
        "pc": pc,
        "jam": jam
    })

    save(REQ_FILE, req)
    print(Fore.GREEN + "✅ Request billing berhasil dikirim!")


def read_request():
    import time
    req = load(REQ_FILE)
    if not req:
        print(Fore.YELLOW + "⚠ Tidak ada request billing.")
        time.sleep(2.2)
        return

    pcdata = load(PC_FILE)
    res = load(RES_FILE)

    print(Fore.BLUE + "\n┏━━━━━━━━━━━ LIST REQUEST ━━━━━━━━━━━┓")
    for i, r in enumerate(req):
        print(f"┃ [{i}] PC {r['pc']} - {r['jam']} Jam")

    pilih = input(Fore.CYAN + '''
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
🢂 Pilih request nomor: ''')

    if not pilih.isdigit():
        print(Fore.RED + "❌ Input tidak valid!")
        time.sleep(1.2)
        return

    idx = int(pilih)
    if idx >= len(req):
        print(Fore.RED + "❌ Nomor request tidak ada!")
        time.sleep(1.2)
        return

    aksi = input(Fore.CYAN + '''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃   Setujui request? (y/n)   ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
🢂 ''')

    data = req[idx]

    if aksi.lower() == 'y':
        pcdata[data['pc']] = {
            "status": "aktif",
            "sisa": data['jam'] * 3600
        }
        res.append(f"✅ PC {data['pc']} disetujui {data['jam']} jam")
        print(Fore.GREEN + "✔ Request disetujui")
        time.sleep(1.2)
    else:
        res.append(f"❌ PC {data['pc']} ditolak")
        print(Fore.RED + "✖ Request ditolak")
        time.sleep(1.2)


    req.pop(idx)
    save(PC_FILE, pcdata)
    save(REQ_FILE, req)
    save(RES_FILE, res)

def readPcLt1():
    import layoutPC
    layoutPC.pcLt1()

def readPcLt2():
    import layoutPC
    layoutPC.pcLt2()
    


def updatePlus():
    pcdata = load(PC_FILE)

    pc = input('''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  Tambah biling PC berapa?  ┃
┃    (contoh PC-1)           ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
🢂 ''')

    if pc not in pcdata:
        print("❌ PC tidak ditemukan!")
        return

    if pcdata[pc]["status"] != "aktif":
        print("⚠ PC lagi ga aktif, ga bisa ditambah biling!")
        return

    jam = input('''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  Tambah berapa jam?        ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
🢂 ''')

    if not jam.isdigit():
        print("❌ Jam harus angka!")
        return

    jam = int(jam)
    tambah_detik = jam * 3600

    pcdata[pc]["sisa"] += tambah_detik

    save(PC_FILE, pcdata)

    print(f"✅ Biling PC {pc} berhasil ditambah {jam} jam")


def delete():
    pc = input(Fore.CYAN + '''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃      Reset PC berapa?      ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
🢂 ''' + Style.RESET_ALL)

    pcdata = load(PC_FILE)

    if pc not in pcdata:
        print(Fore.RED + "❌ PC tidak ditemukan!")
        return

    pcdata[pc] = {
        "status": "kosong",
        "sisa": 0
    }

    save(PC_FILE, pcdata)
    print(Fore.GREEN + "♻ PC berhasil di-reset")
