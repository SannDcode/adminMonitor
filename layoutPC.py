import os
import random
import time
from colorama import*

init(autoreset=True)

statusList = ['Aktif', 'Mau Habis', 'Ga aktip']
member = ['jajang', 'bahlil', 'el-tunjuk']


def pcLt1():
    PCMemberLt1 = {}
    for i in range(1,21):
        PCMemberLt1[f'PC-{i}'] = {
            'namaMember': random.choice(member),
            'status': random.choice(statusList),
            # 'awalMain': awal,
            'sisa': random.randint(0,3620)
        }
    try:
        while True:    
            os.system('cls' if os.name == 'nt' else 'clear')
            print('DASHBOR PC DI LANTAI 1')
            for namaPc, data in PCMemberLt1.items():
                sisa = data['sisa']
                namaMember = data['namaMember']
                ingfo = ' '

                if sisa > 0:
                    data['sisa'] -= 1
                    jam = sisa // 3600
                    menit = (sisa // 60) % 60
                    detik = sisa % 60
                    waktu = f"{jam:02}:{menit:02}:{detik:02}"
                    data['status'] = Fore.GREEN + '🟢 ' + statusList[0] + Fore.RESET
                    ingfo = ' '
                if sisa < 300:
                    data['status'] = Fore.YELLOW + '🟡 ' + statusList[1] + Fore.RESET
                    ingfo = ' waktu pc ini pen abis tuch!'
                if sisa == 0:
                    waktu = "--:--:--"
                    data['status'] = Fore.RED + '🔴 ' + statusList[2] + Fore.RESET
                    ingfo = ' '
                if len(ingfo) == 28:
                    ingfo += '    '+'│'
                else:
                    ingfo += (' '*13)+'│'
                print(f'''
╭[┈┈┈┈┈ 🖥️ {namaPc} ┈┈┈┈┈]╮
│ 𝐒𝐭𝐚𝐭𝐮𝐬 :{data['status']}|
│ 𝐖𝐚𝐤𝐭𝐮 : {waktu}    |
│ 𝐈𝐧𝐟𝐨   : {ingfo}      |
╰──────────────────────╯''')
            print('Noteee!!!: Tekan [CTRL] + [C] untuk kembali ke menu utama')
            time.sleep(1)
    except KeyboardInterrupt:
        return
def pcLt2():
    PCMemberLt2 = {}
    for i in range(21,31):
        PCMemberLt2[f'PC-{i}'] = {
            'namaMember': random.choice(member),
            'status': random.choice(statusList),
            # 'awalMain': awal,
            'sisa': random.randint(0,3620)
        }
    try:
        while True:    
            os.system('cls' if os.name == 'nt' else 'clear')
            print('DASHBOR PC DI LANTAI 2')
            for namaPc, data in PCMemberLt2.items():
                sisa = data['sisa']
                namaMember = data['namaMember']
                ingfo = ' '

                if sisa > 0:
                    data['sisa'] -= 1
                    jam = sisa // 3600
                    menit = (sisa // 60) % 60
                    detik = sisa % 60
                    waktu = f"{jam:02}:{menit:02}:{detik:02}"
                    data['status'] = f'🟢 {statusList[0]}'
                    ingfo = ' '
                if sisa < 300:
                    data['status'] = f'🟡 {statusList[1]}'
                    ingfo = ' waktu pc ini pen abis tuch!'
                if sisa == 0:
                    waktu = "--:--:--"
                    data['status'] = f'🔴 {statusList[2]}'
                    ingfo = ' '
                if len(ingfo) == 28:
                    ingfo += '    '+'│'
                else:
                    ingfo += (' '*13)+'│'
                print(f'''
╭[  {f'🖥️  {namaPc}':^20} ]╮
│ 𝐒𝐭𝐚𝐭𝐮𝐬 : {data['status']}│
│ 𝐖𝐚𝐤𝐭𝐮  : {waktu}      │
│ 𝐈𝐧𝐟𝐨   : {ingfo}          
╰{'─'*24}╯''')
            print('Noteee!!!: Tekan [CTRL] + [C] untuk kembali ke menu utama')
            time.sleep(1)
    except KeyboardInterrupt:
        return