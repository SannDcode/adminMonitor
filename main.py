import os
from colorama import *
import loginMember

os.system('cls' if os.name == 'nt' else 'clear')
init(autoreset=True)

while True:
    konfirm = input(Fore.BLUE + '''
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  Kamu mau pilih yg mana  ┃
┣━━━━━━━━━━━━━━━━━━━━━━━━━━┫
┃ [1] Bikin Biling 📲      ┃
┃ [2] Cek Status 📄        ┃
┃ [0] Keluar ❌            ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━┛
┌[ 𝙋𝙞𝙡𝙞𝙝 𝙤𝙥𝙨𝙞 𝙮𝙖𝙣𝙜 𝙩𝙚𝙧𝙨𝙚𝙙𝙞𝙖 ! ]
└───🢂 ''')

    if konfirm == "1":
        loginMember.buat_biling()
    elif konfirm == "2":
        loginMember.cek_respon()
    elif konfirm == "0":
        break
    else:
        print(Fore.RED + "Input tidak valid!")
