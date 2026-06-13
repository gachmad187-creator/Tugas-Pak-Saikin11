Mata kuliah: Skuruktur Data, Algoritma dan.    Kompleksitas 
Nama: Achmad Gilang Malik Mu’aidy 
Nim: 22250047

1.	Sebuah sekolah ingin menampilkan peringkat nilai siswa dari nilai tertinggi ke nilai terendah. Buat program menggunakan algoritma Bubble Sort atau Insertion Sort untuk mengurutkan data nilai siswa dan menampilkan hasil akhirnya.

2.	Buat program menggunakan algoritma Insertion Sort untuk membantu perpustakaan mengurutkan judul buku secara alfabetis. Program harus mampu menampilkan urutan judul buku sebelum dan sesudah proses pengurutan.


3.	Buat program menggunakan algoritma Bubble Sort untuk membantu sebuah perusahaan ekspedisi mengurutkan waktu pengiriman paket dari yang tercepat hingga yang paling lama. Tampilkan data sebelum dan sesudah proses pengurutan.

1. Mengurutkan Nilai Siswa dari Tertinggi ke Terendah (Bubble Sort)
# Data nilai siswa
nilai = [85, 70, 95, 60, 88, 75]

print("Nilai sebelum diurutkan:")
print(nilai)

# Bubble Sort Descending
n = len(nilai)
for i in range(n):
    for j in range(0, n - i - 1):
        if nilai[j] < nilai[j + 1]:
            nilai[j], nilai[j + 1] = nilai[j + 1], nilai[j]

print("\nNilai setelah diurutkan (tertinggi ke terendah):")
print(nilai)
Output:

Nilai sebelum diurutkan:
[85, 70, 95, 60, 88, 75]

Nilai setelah diurutkan:
[95, 88, 85, 75, 70, 60]

2. Mengurutkan Judul Buku Secara Alfabetis (Insertion Sort)
# Data judul buku
buku = ["Python", "Algoritma", "Database", "Jaringan", "Pemrograman"]

print("Sebelum diurutkan:")
print(buku)

# Insertion Sort
for i in range(1, len(buku)):
    key = buku[i]
    j = i - 1

    while j >= 0 and buku[j] > key:
        buku[j + 1] = buku[j]
        j -= 1

    buku[j + 1] = key

print("\nSesudah diurutkan:")
print(buku)
Output:

Sebelum diurutkan:
['Python', 'Algoritma', 'Database', 'Jaringan', 'Pemrograman']

Sesudah diurutkan:
['Algoritma', 'Database', 'Jaringan', 'Pemrograman', 'Python']

3.Mengurutkan Waktu Pengiriman Paket dari Tercepat ke Terlama (Bubble Sort)
# Data waktu pengiriman (hari)
waktu_pengiriman = [5, 2, 7, 1, 4, 3]

print("Data sebelum diurutkan:")
print(waktu_pengiriman)

# Bubble Sort Ascending
n = len(waktu_pengiriman)
for i in range(n):
    for j in range(0, n - i - 1):
        if waktu_pengiriman[j] > waktu_pengiriman[j + 1]:
            waktu_pengiriman[j], waktu_pengiriman[j + 1] = waktu_pengiriman[j + 1], waktu_pengiriman[j]

print("\nData sesudah diurutkan (tercepat ke terlama):")
print(waktu_pengiriman)

Output:

Data sebelum diurutkan:
[5, 2, 7, 1, 4, 3]

Data sesudah diurutkan:
[1, 2, 3, 4, 5, 7]
