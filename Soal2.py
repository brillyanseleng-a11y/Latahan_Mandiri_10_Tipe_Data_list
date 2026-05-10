bilangan = []
while True:
    input_user = input('Masukkan bilangan (atau done): ')
    if input_user == 'done':
        break
    bilangan.append(float(input_user))
    
if len(bilangan) > 0:
    rata_rata = sum(bilangan) / len(bilangan)
    print(f'Rata-rata: {rata_rata}')
else:
    print('Tidak ada bilangan yang dimasukkan')
    