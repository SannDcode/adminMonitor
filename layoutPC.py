import os
import time
import json
from colorama import *

PC_FILE = "data/pc.json"
init(autoreset=True)

statusList = ['Aktif', 'Mau Habis', 'Ga aktip']

def pcLt1():
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')

            with open(PC_FILE, "r") as f:
                data_all = json.load(f)
                PCMemberLt1 = data_all["lantai1"]

            print('DASHBOR PC DI LANTAI 1')

            for namaPc, data in PCMemberLt1.items():
                sisa = data.get('sisa', 0)
                ingfo = ' '

                if sisa > 0:
                    sisa -= 1
                    jam = sisa // 3600
                    menit = (sisa // 60) % 60
                    detik = sisa % 60
                    waktu = f"{jam:02}:{menit:02}:{detik:02}"
                    status = Fore.GREEN + '🟢 ' + statusList[0] + Fore.RESET
                elif sisa == 0:
                    waktu = "--:--:--"
                    status = Fore.RED + '🔴 ' + statusList[2] + Fore.RESET

                if 0 < sisa < 300:
                    status = Fore.YELLOW + '🟡 ' + statusList[1] + Fore.RESET
                    ingfo = ' waktu pc ini pen abis tuch!'

                if len(ingfo) == 28:
                    ingfo += '    │'
                else:
                    ingfo += (' ' * 13) + '│'

                print(f'''
╭[┈┈┈┈┈ 🖥️  {namaPc} ┈┈┈┈┈]╮
│ 𝐒𝐭𝐚𝐭𝐮𝐬 :{status}|
│ 𝐖𝐚𝐤𝐭𝐮 : {waktu}    |
│ 𝐈𝐧𝐟𝐨   : {ingfo}      |
╰──────────────────────╯''')

                data['sisa'] = sisa

            with open(PC_FILE, "r") as f:
                data_all = json.load(f)

            data_all["lantai1"] = PCMemberLt1

            with open(PC_FILE, "w") as f:
                json.dump(data_all, f, indent=4)


            print('Noteee!!!: Tekan [CTRL] + [C] untuk kembali ke menu utama')
            time.sleep(1)

    except KeyboardInterrupt:
        return

def pcLt2():
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')

            with open(PC_FILE, "r") as f:
                data_all = json.load(f)
                PCMemberLt2 = data_all["lantai2"]

            print('DASHBOR PC DI LANTAI 2')

            for namaPc, data in PCMemberLt2.items():
                sisa = data.get('sisa', 0)
                ingfo = ' '

                if sisa > 0:
                    sisa -= 1
                    jam = sisa // 3600
                    menit = (sisa // 60) % 60
                    detik = sisa % 60
                    waktu = f"{jam:02}:{menit:02}:{detik:02}"
                    status = Fore.GREEN + '🟢 ' + statusList[0] + Fore.RESET
                elif sisa == 0:
                    waktu = "--:--:--"
                    status = Fore.RED + '🔴 ' + statusList[2] + Fore.RESET

                if 0 < sisa < 300:
                    status = Fore.YELLOW + '🟡 ' + statusList[1] + Fore.RESET
                    ingfo = ' waktu pc ini pen abis tuch!'

                if len(ingfo) == 28:
                    ingfo += '    │'
                else:
                    ingfo += (' ' * 13) + '│'

                print(f'''
╭[┈┈┈┈┈ 🖥️  {namaPc} ┈┈┈┈┈]╮
│ 𝐒𝐭𝐚𝐭𝐮𝐬 :{status}|
│ 𝐖𝐚𝐤𝐭𝐮 : {waktu}    |
│ 𝐈𝐧𝐟𝐨   : {ingfo}      |
╰──────────────────────╯''')

                data['sisa'] = sisa

            data_all["lantai2"] = PCMemberLt2
            with open(PC_FILE, "w") as f:
                json.dump(data_all, f, indent=4)

            print('Noteee!!!: Tekan [CTRL] + [C] untuk kembali ke menu utama')
            time.sleep(1)

    except KeyboardInterrupt:
        return
