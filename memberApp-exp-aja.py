cek = input('''Kamu udah punya member belum ? 😅(y/n)''')
if cek == 'y' or 'Y':
    print('Ayu login dulu ! 😋')
    nama = input('Masukin nama panggil kmu : ')
    usn = input('Masukin username kmu : ')
    pw = input('Masukin password kmu : ')
    
elif cek == 'n' or 'N':
    print('Regist dulu yeah ! 👉🏼👈🏼>//<  ')
    nama = input('Masukin nama panggil kmu : ')
    usn = input('Masukin username kmu : ')
    pw = input('Masukin password kmu : ')

    print('REGISTRASI BERHASIL ! 🎉 Sekarang kamu bisa login')
else:
    print('masukin opsi yang bener, y atau n ?!! 🙄')