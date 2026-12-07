# PBB Terpatuh
PBB Terpatuh ini disusun untuk memberikan penilaian objektif mengenai tingkat kepatuhan wajib pajak dalam pemenuhan kewajiban Pajak Bumi dan Bangunan (PBB) Perdesaan  Perkotaan. Tujuannya adalah mengapresiasi wajib pajak dengan rekam jejak terbaik dan mendorong optimalisasi Pendapatan Asli Daerah.

## Kriteria Filtering 1
- Ketepatan Waktu. Pelunasan dilakukan jauh sebelum tanggal jatuh tempo Surat Pemberitahuan Pajak Terutang.
- Tertib Administrasi. Tidak memiliki riwayat tunggakan pokok maupun denda administrasi pada tahun-tahun sebelumnya.
- Volume dan Nilai Pembayaran. Konsistensi pemenuhan kewajiban nominal ketetapan pajak secara penuh.
- Usia Ketetapan. 2 Tahun
- Jenis Objek. Selain kode 1, 2, 3
    - Kode Jenis Objek 1, 2, 3 **Objek Aktif** (1 tanah bangunan, 2 kavling siap bangun, 3 tanah kosong)
    - Kode Jenis Objek 4, 5 **5 Objek Tidak Aktif dan 4 Fasum**
- BUKU 

    | NO    | BUKU         | RANGE                 |
    | :---  | :------------| :-------------------- |
    | 1     | BUKU 1       | 0 sd 100.000          |
    | 2     | BUKU 2       | 100.000 sd 500.000    |
    | 3     | BUKU 3       | 500.000 sd 2000.000   |
    | 4     | BUKU 4       | 2000.000 sd 5000.000  |
    | 5     | BUKU 5       | 5000.000 sd seterusnya|

- Kata Kunci.

    | NO    | JENIS OBJEK         | KATA KUNCI                  |
    | :---  | :------------------ | :---------------------------|
    |   1   | Fasilitas Pemakaman | KUBURAN, MAKAM, MAKOM       |
    |   2   | Tempat Ibadah       | MASJID, MESJID, MUSOLA, MUSOLLA, MUSHOLA | 
    |       | Tempat Ibadah       | MUSOLLAH, MUSALA, MUSALLA, MUSALLAH,  |
    |       | Tempat Ibadah       | MUSHOLLA, MUSHOLLAH, MUSHALA, MUSHALLA |
    |       | Tempat Ibadah       | MUSHALLAH, LANGGAR           |
    |   3   | Pemerintah         | PEMERINTAH, PEMDA, KANTOR, KEPALA DESA       |
    |       | Pemerintah         | BENGKOK DESA, TANAH NEGARA       |
    |   4   | Kesehatan         | Kesehatan. PUSKESMAS, SAKIT |
    |   5   | Pendidikan         | SEKOLAH, SD, SDN, SMP, SMPN, SMA, SMAN, SMK |
    |       | Pendidikan         | SEKOLAH, SD, SDN, SMP, SMPN, SMA, SMAN, SMK |
    |       | Pendidikan         | SEKOLAH, SD, SDN, SMP, SMPN, SMA, SMAN, SMK |
    |   6   | Wakaf             |  WAKAF, WAKAP, WAQAF, WAQAP |
    |   7   | Pendidikan         | PT, PT. CV, CV. |
     
 ## Kriteria Filtering 2 
 - Subjek Berdasarkan jenis kode Pekerjaan. Kode Pekerjaan :

    | NO   | KODE  | KETERANGAN |
    | :--- | :---  | :--------- |
    |    1 | 0     | Lainnya   |
    |   2  | 1     | PNS       |
    |  3   | 2     | PENSIUN   |
    |   4  | 3     |           | 

- Status Subjek. Kode Status :
 
    | NO   | KODE  | KETERANGAN |
    | :--- | :---  | :--------- |
    |   1  | 0     | PEMILIK    |
    |   2  | 1     | PENYEWA    | 
    |   3  | 2     | PENGELOLA  |
    |   4  | 3     | PEMAKAI    | 
    |   5  | 4     | SENGKETA   | 

- Status Objek Penggunaan. Kode Status :
 
    | NO   | KODE  | KETERANGAN        | NJKP %        |
    | :--- | :---  | :-----------------| :------------ |
    |   1  | 0     | DEFAULT           | 0%            |
    |   2  | 1     | LAHAN PRODUKSI    | 60%           |
    |   3  | 2     | 10 KECAMATAN      | 45%           |
    |   4  | 3     | PIPA GAS & TOL    | 70%           |

## Kriteria Filtering 3 
Dasar Peraturan Daerah No 07 Tahun 2023 Pasal 4 ayat 3. PBB Pengecualian berdasarkan objek :
- Pemerintahan dan lainnya yang tercatat sebagai barang milik negara atau milik daerah Kabupaten Serang
- Fasum Keagamaan. Keagamaan, Panti Sosial, Kesehatan, Pendidikan, Kebudayaan 
- Fasum Purbakala. Kuburan, Peninggalan dan sejenisnya 
- Fasum Hutam. Hutan Lindung, Hutan Wisata, Tanah Negara, Tanah Desa dan Sejenisnya
- Fasum Diplomatik.  Konsultan, diplomatik, Lembaga Internasional
- Fasum Jalan. Jalan Kerta Api atau sejenisnya
- Fasum Tempat. Tempat yang disahkan oleh **Bupati**
    

## Undian-PBB
Aplikasi undian PBB terpatuh dengan Interface Desktop untuk mengundi NOP PBB P2

### Equipment
#### Python 
- Python 10^
- Pandas, CSV, FLET

#### MySQL
- Database name 'bapenda'
- Tabel undian [no auto increment, nop varchar(64), nama varchar(64), keterangan varchar(64)]

#### Data terpatuh
- Format CSV dengan nama file nop_terpatuh.csv
- format tabel NO, NOP, Total, LUAS, STATUS, NM_WP,DIBAYAR
  
 | NO | NOP | Total | LUAS | STATUS | NM_WP | DIBAYAR |
|---:|---|---:|---:|---|---|---:|
| 0 | 36.04.010.001.001-0009.0 | 27 | 7542.0 | 3 | HASAN | 217210 | 

# 



## User Guideline
1. Siapkan aplikasi Undian PBB-P2 dan komputer.
2. Impor data peserta PBB-P2 yang sudah difilter dan divalidasi oleh petugas pajak.
3. Periksa jumlah peserta yang berhasil dimuat.
4. Validasi data peserta untuk memastikan data benar.
5. Masukkan/atur daftar hadiah yang akan diundi.
6. Klik Mulai Undian.
7. Tunggu sampai proses pengundian berhenti dan pemenang ditampilkan.
8. Periksa data pemenang: NOP, nama, dan kecamatan.
9. Klik Konfirmasi/Simpan Pemenang.
10. Lanjutkan ke hadiah berikutnya.
11. Setelah seluruh hadiah selesai, buka Daftar Hasil Undian.
12. Export/simpan hasil undian.
13. Backup hasil dan log pengundian.
14. Gunakan hasil tersebut untuk berita acara pengundian.
| 1 | 36.04.010.001.001-0014.0 | 27 | 3065.0 | 3 | TUBU | 88272 | 
  
