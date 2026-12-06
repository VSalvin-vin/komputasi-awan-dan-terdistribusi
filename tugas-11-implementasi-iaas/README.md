# Tugas 11 (Pekan 11) — Implementasi IaaS

Materi terkait: Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh server Linux kustom untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan biaya minimal.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita sengaja mengganti dengan Docker container sebagai simulasi VM, supaya:

* Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
* Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
* Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

Konsekuensi yang harus kalian sadari dan analisis (bagian penting dari penilaian tugas ini): container Docker bukan virtualisasi penuh seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi perusahaan yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   * Backup otomatis: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   * Log rotation & cleanup: menghapus/mengompres log lebih dari N hari.
   * Health check: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti user data script di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

### 1. Mengapa skenario ini termasuk IaaS (bukan PaaS/SaaS)?

Pada model IaaS, penyedia cloud hanya mengelola infrastruktur fisik: server, jaringan, penyimpanan, dan lapisan virtualisasi. Sisanya menjadi tanggung jawab pengguna: sistem operasi, instalasi paket, runtime, konfigurasi, dan aplikasi/skrip.

Dalam skenario backup otomatis ini, kelompok memilih base image OS penuh (`ubuntu:22.04`), meng-install `cron` dan `rsync`, menulis `provision.sh`, mengatur jadwal cron, dan menentukan folder sumber serta tujuan backup. Semua itu adalah pekerjaan di level OS ke atas, sehingga termasuk IaaS. Pada PaaS, pengguna cukup mengunggah kode dan platform yang mengurus OS, runtime, serta penjadwalan. Pada SaaS, pengguna hanya memakai aplikasi jadi tanpa mengelola apa pun di bawahnya.

| Lapisan | Dikelola oleh (IaaS) |
|---|---|
| Hardware, jaringan, hypervisor | Penyedia cloud |
| Sistem operasi & patching | Pengguna (kelompok) |
| Runtime / tools (cron, rsync) | Pengguna (kelompok) |
| Aplikasi / skrip otomasi & datanya | Pengguna (kelompok) |

### 2. Docker container vs VM sungguhan

| Aspek | Docker container | VM |
|---|---|---|
| Isolasi | Berbagi kernel dengan host, isolasi lewat namespace & cgroup | Kernel sendiri, terisolasi penuh lewat hypervisor |
| Overhead | Ringan, start dalam hitungan detik, memakai sedikit RAM | Lebih berat, ada guest OS lengkap, start lebih lama |
| Ukuran | Image kecil | Disk image besar |
| Keamanan | Permukaan serangan lebih besar karena kernel dipakai bersama | Isolasi lebih kuat |

Container lebih cocok untuk aplikasi/microservice yang ringan, cepat di-deploy, dan jumlahnya banyak. VM lebih cocok untuk beban kerja yang butuh isolasi kuat, OS atau kernel berbeda, atau meniru server utuh.

Simulasi Docker ini tidak cukup merepresentasikan IaaS asli ketika perusahaan membutuhkan kernel Linux kustom atau modul kernel tertentu, OS yang berbeda dari host (mis. Windows di atas host Linux), isolasi penuh antar-tenant, atau pengelolaan layanan seperti `systemd`, disk/volume, dan jaringan virtual yang lengkap seperti di cloud. Pada percobaan ini juga terlihat `provision.sh` berjalan sebagai PID 1, tanpa init system penuh seperti pada VM sungguhan.

### 3. Estimasi kasar jika di-deploy ke VM cloud

Beban kerja skenario ini sangat ringan (rsync dan cron saja), sehingga **AWS EC2 t2.micro** (1 vCPU, 1 GiB RAM) dengan disk EBS sekitar 8 GB sudah cukup.

Estimasi biaya di luar batas Free Tier (harga on-demand region us-east-1, perkiraan kasar, perlu dicek ulang di AWS Pricing Calculator):

| Komponen | Perkiraan per bulan |
|---|---|
| EC2 t2.micro (±730 jam × ~$0,0116) | ± $8,5 |
| EBS gp3 8 GB (~$0,08/GB) | ± $0,64 |
| Public IPv4 (~$0,005/jam) | ± $3,65 |
| **Total** | **± $13 / bulan** |

Free Tier hanya berlaku dalam batas tertentu (jam pemakaian dan periode akun), sehingga setelah melewati batas tersebut biaya di atas mulai ditagihkan. Untuk backup, perlu ditambah biaya penyimpanan (mis. snapshot EBS atau S3) yang bergantung pada ukuran data.

## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
