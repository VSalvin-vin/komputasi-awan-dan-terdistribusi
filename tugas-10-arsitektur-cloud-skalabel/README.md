# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

**Materi terkait:** Workload Distribution, Resource Pooling, Dynamic/Horizontal/Vertical Scalability, Load Balancing.

## Studi Kasus

Situs web tiket konser "TicketGo" **mogok total** karena tidak mampu menangani lonjakan **1 juta pengguna dalam 1 menit** saat penjualan tiket dibuka (fenomena *thundering herd*). Server tunggal mereka kehabisan koneksi dan CPU 100% dalam hitungan detik.

## Tugas Kelompok

Simulasikan (di laptop, memakai Docker Compose) sebuah arsitektur dengan **Load Balancer** di depan **beberapa instance aplikasi identik**, lalu buktikan dengan load test sederhana bahwa distribusi beban benar-benar terjadi.

### Yang Sudah Disediakan

- `app/app.py` — skeleton server HTTP super sederhana yang mengembalikan ID instance-nya sendiri (supaya kalian bisa melihat request mana ditangani instance mana).
- `nginx/nginx.conf` — skeleton konfigurasi Nginx sebagai Load Balancer, dengan 3 backend (`app1`, `app2`, `app3`).
- `docker-compose.yml` — skeleton yang menjalankan 3 instance `app` + 1 `nginx` sebagai LB.
- `load_test.py` — skeleton script pengirim request konkuren untuk menguji distribusi beban.

### Langkah Kerja

1. Lengkapi `# TODO` di `app/app.py` (kembalikan `INSTANCE_ID` dari environment variable di response).
2. Lengkapi `# TODO` di `nginx/nginx.conf` (buat `upstream` block berisi 3 backend, gunakan di `proxy_pass`).
3. Jalankan:
   ```bash
   docker compose up --build
   ```
4. Lengkapi `load_test.py` untuk mengirim **N request konkuren** (mis. 300 request, 30 thread) ke `http://localhost:8080/`, lalu hitung berapa kali masing-masing instance (`app1`/`app2`/`app3`) menangani request — buktikan beban **terdistribusi**, bukan selalu ke satu instance saja.
5. **Simulasikan scale-up manual**: tambah 1 instance lagi (`app4`) di `docker-compose.yml` + `nginx.conf`, restart, ulangi load test, bandingkan distribusi beban.
6. **Simulasikan Vertical Scaling** untuk perbandingan: jalankan **1 instance saja** tapi beri batas resource lebih besar (`docker run --cpus=2 --memory=1g ...` atau field `deploy.resources` di compose), lakukan load test yang sama, catat latensi/kegagalan dibanding skenario horizontal 3 instance.

## Analisis yang Wajib Ditulis di `README.md`

1. Bukti distribusi beban (angka request per instance) dari load test horizontal.

Pengujian load balancing dilakukan menggunakan **300 request** dengan tingkat concurrency sebanyak **30** request menuju Nginx (`localhost:8080`).
### Hasil Distribusi Request

| Instance | 3 Instance | 4 Instance |
|---|---:|---:|
| app1 | 100 | 75 |
| app2 | 100 | 75 |
| app3 | 100 | 75 |
| app4 | - | 75 |
| **Request Gagal** | **0** | **0** |

Berdasarkan hasil pengujian, beban berhasil didistribusikan secara merata ke seluruh instance karena Nginx menggunakan algoritma **Round Robin**.
Ketika jumlah instance ditingkatkan dari 3 menjadi 4, jumlah request yang diterima setiap instance berkurang dari 100 menjadi 75 request. Hal ini menunjukkan bahwa instance baru dapat langsung bergabung dan ikut menangani beban tanpa mengganggu instance yang sudah berjalan.



2. Perbandingan hasil **Horizontal Scaling (3-4 instance kecil)** vs **Vertical Scaling (1 instance besar)** — mana yang lebih tangguh untuk skenario *thundering herd* seperti TicketGo, dan kenapa.

Pengujian dilakukan untuk membandingkan performa horizontal scaling dengan vertical scaling dalam menangani 300 request.
### Hasil Pengujian
| Skenario | Durasi 300 Request | Throughput | Request Gagal |
|---|---:|---:|---:|
| Horizontal (3 Instance) | 2,29 detik | ±131 req/s | 0 |
| Horizontal (4 Instance) | 2,62 detik | ±115 req/s | 0 |
| Vertical (1 Instance, 2 CPU, 1 GB RAM) | 9,57 detik | ±31 req/s | 0 |

### Analisis Hasil
Berdasarkan hasil pengujian, horizontal scaling menunjukkan performa yang lebih baik dibandingkan vertical scaling. Berikut beberapa alasannya:

**1. Waktu Pemrosesan Lebih Cepat**
Horizontal scaling dengan 3 instance mampu menyelesaikan 300 request dalam waktu 2,29 detik, sedangkan vertical scaling membutuhkan 9,57 detik. Dengan demikian, horizontal scaling memiliki waktu pemrosesan sekitar 4 kali lebih cepat.
Hal ini disebabkan oleh penggunaan beberapa proses aplikasi yang berjalan secara paralel pada horizontal scaling. Sementara itu, aplikasi Python pada pengujian vertical scaling hanya menggunakan satu proses sehingga pemrosesan request lebih terbatas. Penambahan CPU tidak selalu meningkatkan performa secara signifikan karena adanya keterbatasan seperti Global Interpreter Lock (GIL).

**2. Mengurangi Single Point of Failure**
Pada horizontal scaling, apabila salah satu instance mengalami kegagalan, Nginx masih dapat mengalihkan request ke instance lainnya. Sebaliknya, pada vertical scaling yang hanya menggunakan satu instance, kegagalan server dapat menyebabkan seluruh layanan tidak dapat diakses.

**3. Skalabilitas Lebih Fleksibel**
Horizontal scaling memungkinkan penambahan instance baru tanpa harus menghentikan instance yang sedang berjalan. Hal ini dibuktikan ketika app4 ditambahkan dan langsung menerima sebagian beban request.
Sementara itu, vertical scaling memiliki keterbatasan pada kapasitas perangkat keras server. Peningkatan kapasitas CPU atau RAM juga dapat memerlukan proses restart atau downtime, bergantung pada konfigurasi server.

Berdasarkan pengujian, horizontal scaling lebih unggul dibandingkan vertical scaling dalam skenario yang diuji. Horizontal scaling memberikan waktu pemrosesan lebih cepat, distribusi beban yang merata, serta fleksibilitas dalam menambahkan instance. Dengan demikian, pendekatan horizontal scaling lebih sesuai untuk menangani lonjakan request (*thundering herd*) pada sistem seperti TicketGo.

3. Jelaskan **keterbatasan simulasi ini** dibanding *auto-scaling* cloud sungguhan (mis. AWS Auto Scaling Group): di sini kalian menambah instance **manual**, sedangkan cloud asli menambah/mengurangi instance **otomatis berdasarkan metrik** (CPU, jumlah request) tanpa campur tangan manusia. Jelaskan komponen apa yang dibutuhkan agar proses manual kalian bisa jadi otomatis (mis. metric collector + auto-scaler + health check).

Pada simulasi ini, proses scale-up masih dilakukan secara manual, yaitu dengan menambahkan `app4` pada file `docker-compose`, menambahkan server `app4` pada `nginx.conf`, kemudian menjalankan `nginx -s reload` agar konfigurasi baru diterapkan.
Berbeda dengan AWS Auto Scaling Group, proses penambahan dan pengurangan instance dapat dilakukan secara otomatis berdasarkan metrik tertentu, seperti penggunaan CPU dan jumlah request. Instance baru juga dapat langsung didaftarkan ke load balancer, sedangkan instance yang mengalami kerusakan dapat digantikan secara otomatis.
Selain itu, seluruh instance pada simulasi ini masih menggunakan CPU dari satu laptop yang sama. Sementara itu, pada cloud, setiap instance dapat berjalan pada mesin virtual dengan sumber daya masing-masing.

#### Komponen yang Dibutuhkan agar Proses Manual Menjadi Otomatis
Agar proses scaling pada simulasi ini dapat berjalan otomatis, diperlukan beberapa komponen berikut.
1. **Metric Collector (Monitoring)**
   Komponen ini digunakan untuk memantau kondisi setiap instance, seperti penggunaan CPU, memori, jumlah request per detik, dan latensi. Data tersebut nantinya digunakan sebagai dasar untuk menentukan apakah sistem perlu melakukan scaling.
   Contoh: Prometheus + cAdvisor dan Amazon CloudWatch.

2. **Auto-scaler (Scaling Policy)**
   Komponen ini menentukan kapan instance perlu ditambah atau dikurangi berdasarkan hasil monitoring. Aturannya dapat dibuat sesuai kebutuhan sistem.
   Contoh aturan:
   - CPU rata-rata lebih dari 60% selama 1 menit → tambah 2 instance.
   - CPU di bawah 20% selama 10 menit → kurangi 1 instance.
   - Jumlah instance minimal 3 dan maksimal 50.
   Contoh: AWS Auto Scaling Group (ASG) dan Kubernetes Horizontal Pod Autoscaler (HPA).

3. **Orchestrator / Provisioner**
   Komponen ini digunakan untuk membuat dan menghapus instance secara otomatis berdasarkan keputusan dari auto-scaler. Instance yang dibuat menggunakan template konfigurasi yang sama agar pengaturannya tetap konsisten.
   Pada simulasi ini, proses tersebut masih dilakukan secara manual ketika menambahkan `app4`.
   Contoh: AWS Launch Template, Kubernetes Deployment, dan Docker Swarm.

4. **Service Discovery + Dynamic Load Balancer**
   Komponen ini memungkinkan instance baru dikenali dan langsung dimasukkan ke dalam daftar backend load balancer. Dengan begitu, kita tidak perlu lagi mengubah `nginx.conf` dan menjalankan `nginx -s reload` secara manual setiap kali menambah instance.
   Contoh: AWS ALB Target Group, Kubernetes Service, dan Traefik.

5. **Health Check**
   Komponen ini digunakan untuk memeriksa apakah setiap instance masih berjalan dengan baik. Pemeriksaan dapat dilakukan secara berkala melalui endpoint seperti `/health`. Jika ada instance yang bermasalah, load balancer dapat berhenti mengirimkan request ke instance tersebut, kemudian sistem dapat menggantinya dengan instance baru.

6. **Cooldown**
   Cooldown merupakan jeda waktu setelah scaling dilakukan sebelum sistem mengambil keputusan scaling berikutnya. Hal ini diperlukan agar sistem tidak terus-menerus menambah dan mengurangi instance hanya karena penggunaan CPU mengalami perubahan dalam waktu singkat. Kondisi tersebut dikenal sebagai *flapping*.

Dengan komponen-komponen tersebut, proses yang sebelumnya dilakukan secara manual dapat berjalan otomatis. Sistem dapat memantau beban, menentukan kebutuhan instance, menambah atau mengurangi instance, serta memastikan instance yang tersedia dapat menerima request.

## Struktur Submission

```
tugas-10-arsitektur-cloud-skalabel/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── app/
│   └── app.py
├── nginx/
│   └── nginx.conf
├── load_test.py
└── bukti/          # Output load test (horizontal vs vertical), screenshot docker compose ps
```

## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).
