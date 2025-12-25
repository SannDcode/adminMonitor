import os
from colorama import*
while True:
    import layoutPC
    os.system('cls' if os.name == 'nt' else 'clear')
    konfirm = input(Fore.BLUE +f'''
┏━━━━━━━━━━━━━━━━━━━━━━━━━┓   ⠀⣶⣶⣶⣶⣶⣦⣤⣀⠀⠀⠀⠀⠀⠀⣠⣶⣶⠖
┃ {'Monitor Admin 👽':^22} ┃   ⠀⣿⣿⡟⠛⠛⠿⣿⣿⣷⡀⠀⠀⠀⣴⣿⣿⠋⠀⡀⠀⠀⠀
┣━━━━━━━━━━━━━━━━━━━━━━━━━┫   ⠀⣿⣿⡇⠀⠀⠀⠀⠻⣿⣿⣄⢀⣾⣿⡿⠁⠀⡴⠁⠀⠀
┃ [.]  Cek Pc Lt 1 ➡      ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠙⣿⣿⣿⣿⠟⠀⢀⡞⠀⠀⠀⠀𝑩 𝒆  𝑭 𝒊 𝒗 𝒆
┃ [..] Cek Pc Lt 2 ↗      ┃   ⠀⣿⣿⣷⣶⣶⣶⣶⣤⣄⡈⢿⣿⠏⠀⢠⠏⠀⠀ ⠀⢀⠀⠀⢀⢀⠀⢀⣀⡀⢀⠀⠀⣀⣀⠀⠀⡀⠀⢀⡀⠀⠀
┃ [+]  Bikin Biling 📲    ┃   ⠀⣿⣿⡟⠛⠛⠛⠻⠿⣿⣿⣦⠃⠀⣰⣧⡀⠀⠀⠀⠀⠘⣇⢠⠏⢸⠀⠿⣄⡁⢸⠀⡞⠁⠈⢳⠀⡟⢦⢸⡇
┃ [++] Tambah Biling ➕   ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠈⢿⣿⡇⠈⢿⣿⣷⡀⠀⠀⠀⠀⠘⠟⠀⠸⠀⠦⠤⠟⠸⠀⠳⠤⠤⠟⠀⠇⠈⠻⠇
┃ [+]  Kurangin Biling ➖ ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠀⠘⡟⠁⠀⠈⢻⣿⣷⡄⠀⠀
┃ [--] Hapus Biling ♻     ┃   ⠀⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⣿⡄⠀⠀
┃ [x] Logout 📤           ┃   ⠀⠛⠛⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⠛⠁⠀⠀
┗━━━━━━━━━━━━━━━━━━━━━━━━━┛   
┌[ 𝙋𝙞𝙡𝙞𝙝 𝙤𝙥𝙨𝙞 𝙮𝙖𝙣𝙜 𝙩𝙚𝙧𝙨𝙚𝙙𝙞𝙖 ! ]
└───🢂 ''')
    if konfirm == '.':
        layoutPC.pcLt1()
    elif konfirm == '..':
        layoutPC.pcLt2()