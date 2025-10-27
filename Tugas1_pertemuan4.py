
gaji_pokok = 300000

tunjangan_jabatan_dict = {
    1: 0.05,
    2: 0.10,
    3: 0.15 }

tunjangan_pendidikan_dict = {
    'SMA': 0.025,
    'D1': 0.05,
    'D3': 0.20,
    'S1': 0.30 }

nama = input("Masukkan nama karyawan: ")
golongan = int(input("Masukkan golongan jabatan (1/2/3): "))
pendidikan = input("Masukkan tingkat pendidikan (SMA/D1/D3/S1): ").upper()
jam_kerja = int(input("Masukkan jumlah jam kerja hari ini: "))

tunjangan_jabatan = tunjangan_jabatan_dict.get(golongan, 0) * gaji_pokok

tunjangan_pendidikan = tunjangan_pendidikan_dict.get(pendidikan, 0) * gaji_pokok

lembur = max (0, jam_kerja - 8)
honor_lembur = lembur * 3500


total_gaji = gaji_pokok + tunjangan_jabatan + tunjangan_pendidikan + honor_lembur

print("\n===== SLIP GAJI KARYAWAN =====")
print(f"Nama Karyawan       : {nama}")
print(f"Golongan Jabatan    : {golongan}")
print(f"Pendidikan          : {pendidikan}")
print(f"Jam Kerja           : {jam_kerja} jam")
print(f"Gaji Pokok          : Rp {gaji_pokok:,}")
print(f"Tunjangan Jabatan   : Rp {tunjangan_jabatan:,.0f}")
print(f"Tunjangan Pendidikan: Rp {tunjangan_pendidikan:,.0f}")
print(f"Honor Lembur        : Rp {honor_lembur:,.0f}")
print(f"Total Gaji          : Rp {total_gaji:,.0f}")
print("==============================")
