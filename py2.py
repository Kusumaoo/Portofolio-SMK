total = int(input('Masukkan total belanja: Rp '))

if total > 500000:
    diskon = 0.20
elif total >= 200000:
    diskon = 0.10
else:
    diskon = 0

total_bayar = total - (total * diskon)
print('Diskon:', int(diskon * 100), '%')
print('Total yang harus dibayar: Rp', int(total_bayar))