import os
from config_biling import *
from colorama import*
while True:
    import layoutPC
    os.system('cls' if os.name == 'nt' else 'clear')
    konfirm = input(Fore.BLUE +f'''
┏━━━━━━━━━━━━━━━━━━━━━━━━━┓   
┃ {'Monitor Admin 👽':^22} ┃  ⠀⣶⣶⣶⣶⣶⣦⣤⣀⠀⠀⠀⠀⠀⠀⣠⣶⣶⠖⠀⠀
┣━━━━━━━━━━━━━━━━━━━━━━━━━┫    ⣿⣿⡟⠛⠛⠿⣿⣿⣷⡀⠀⠀⠀⣴⣿⣿⠋⠀⡀⠀
┃ [r]  Cek req membeer    ┃⠀   ⣿⣿⡇⠀⠀⠀⠀⠻⣿⣿⣄⢀⣾⣿⡿⠁⠀⡴⠁⠀⠀
┃ [.]  Cek Pc Lt 1 ➡      ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠙⣿⣿⣿⣿⠟⠀⢀⡞⠀⠀⠀⠀𝑩 𝒆  𝑭 𝒊 𝒗 𝒆
┃ [..] Cek Pc Lt 2 ↗      ┃   ⠀⣿⣿⣷⣶⣶⣶⣶⣤⣄⡈⢿⣿⠏⠀⢠⠏⠀⠀ ⠀⢀⠀⠀⢀⢀⠀⢀⣀⡀⢀⠀⠀⣀⣀⠀⠀⡀⠀⢀⡀⠀⠀
┃ [+]  Bikin Biling 📲    ┃   ⠀⣿⣿⡟⠛⠛⠛⠻⠿⣿⣿⣦⠃⠀⣰⣧⡀⠀⠀⠀⠀⠘⣇⢠⠏⢸⠀⠿⣄⡁⢸⠀⡞⠁⠈⢳⠀⡟⢦⢸⡇
┃ [++] Tambah Biling ➕   ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠈⢿⣿⡇⠈⢿⣿⣷⡀⠀⠀⠀⠀⠘⠟⠀⠸⠀⠦⠤⠟⠸⠀⠳⠤⠤⠟⠀⠇⠈⠻⠇⠀⠀
┃ [--] Hapus Biling ♻     ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠀⠘⡟⠁⠀⠈⢻⣿⣷⡄
┃ [x] Logout 📤           ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⣿⡄⠀⠀
┗━━━━━━━━━━━━━━━━━━━━━━━━━┛   ⠀⠛⠛⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⠛⠁⠀⠀
┌[ 𝙋𝙞𝙡𝙞𝙝 𝙤𝙥𝙨𝙞 𝙮𝙖𝙣𝙜 𝙩𝙚𝙧𝙨𝙚𝙙𝙞𝙖 ! ]
└───🢂 ''')
    if konfirm == '+':
        create()
    elif konfirm == 'r':
        read_request()
    elif konfirm == '.':
        readPcLt1()
    elif konfirm == '..':
        readPcLt2()
    elif konfirm == '++':
        updatePlus()
    elif konfirm == '--':
        delete()
    elif konfirm == 'x' or konfirm == 'X':
        exit()
    else:
        print('𝙈𝙖𝙖𝙛 𝙩𝙚𝙧𝙟𝙖𝙙𝙞 𝙠𝙚𝙨𝙖𝙡𝙖𝙝𝙖𝙣 𝙞𝙣𝙥𝙪𝙩, 𝙢𝙤𝙝𝙤𝙣 𝙢𝙖𝙨𝙪𝙠𝙠𝙖𝙣 𝙨𝙚𝙨𝙪𝙖𝙞 𝙤𝙥𝙨𝙞 𝙮𝙖𝙣𝙜 𝙩𝙚𝙧𝙨𝙚𝙙𝙞𝙖 ‼')