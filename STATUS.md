# STATUS — u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

Kompetisi: "Shortest Path Blitz: Fastest Solver Wins" — hadiah $2
(1st $1.30 / 2nd $0.40 / 3rd $0.30). Tutup 2026-12-12T23:00:00Z
(13 Des 06:00 WIB). Batas submit harian: **5/hari**. Harness program/v1,
Python 3.13 stdlib-only.

## Solver

`main.py` — Dijkstra eksak (integer Python, tanpa float) sekali per source
yang berbeda; query dikelompokkan per source lalu per target; pencarian
berhenti begitu semua target source itu settled.

Strategi kecepatan:
- Parse semua integer dalam satu pass (`map(int, data.split())`).
- Hanya bobot minimum dari edge paralel yang dipakai (dedup via dict).
- Adjacency dalam bentuk CSR flat arrays (`to`/`wt`/`start`) — inner loop
  tanpa tuple.
- Array jarak ber-stempel generasi, dialokasi sekali untuk semua source
  (tanpa alokasi list-N baru per source — penting untuk test 291 source).
- `heapq` dengan binding lokal; berhenti dini per source.
- Menangani bobot 0, self-loop, s == t (= 0), node tak terjangkau (= -1),
  graf kosong, N = 1. Output deterministik.

`main.py` ditulis dalam 1 write + 3 edit call terpisah (revisi nyata:
CSR + stamped dist, lalu lokalisasi binding hot loop).

## Hasil uji lokal (mesin ini, Python 3.12 kecuali dinyatakan lain)

Contoh publik (vs expected output kit):
- ex1-brief: PASS, ~45 ms
- ex2-edges: PASS, ~42–45 ms
- ex3-single: PASS, ~44 ms
- p1-practice (13.003 node, 27.207 edge, 10.000 query, 3 source):
  PASS, ~202–236 ms (Python 3.12); 265 ms di Python 3.13.18 lokal.
  (Referensi kit: 0,38 dtk di grader, 0,05–0,08 dtk di laptop M4.)

grade-local kit (driver process, Python 3.13.18):
- **100/100 poin, 4/4 case lolos** (ex1 25, ex2 25, ex3 25, p1 25);
  L1 regrade reproduced byte for byte.
  result_sha256 7f4bd0c29ffc356ba67498fa91194f25e005fd04e5eb0009b4a74b5a9782add6
  (catatan: sha ini tidak akan sama dengan server karena Node lokal v24
  vs server v26 — skor tidak terpengaruh.)

Brute-force vs Floyd-Warshall (graf acak kecil, bobot 0 / 1e12 / acak,
termasuk s == t): 60 trial, **0 mismatch (100% cocok)**.

Determinisme: 2 run berturut-turut pada p1-practice dan ex2-edges
**byte-identik**.

Edge case eksplisit (stdin, Python 3.13): N=1 tanpa edge, query 0 0
-> 0, 0, 0; bobot 0 + 1e12 + self-loop + tak terjangkau ->
1000000000000, 0, -1, 0, 0 — semua benar.

Kecepatan sintetis mendekati batas (reach <= 160.000, sesuai aturan):
- A2: 6 komponen, N=25.000 M=60.000 Q=50.000, 6 source — 0,492 dtk
- A3: random N=15.000 M=30.000 Q=15.000, 2 source — 0,196 dtk
- A4: 50.000 query atas 25 pasang, 6 source — 0,216 dtk
- B: chain N=20.000 bobot 1e11–1e12, Q=10.001, 3 source — 0,197–0,234 dtk
- C: fan-out N=21.003 M=52.120 Q=10.001, 2 source — 0,188–0,198 dtk
- D: 150 graf kecil, 291 source, 1.054 query — 0,169–0,177 dtk
- E: tanpa edge N=1.000 Q=603 — 0,041–0,044 dtk
- F: bobot 0/1/2, N=12.345 M=35.249 Q=10.000 — 0,202–0,209 dtk
Semua jauh di bawah cap 1,65 dtk (0,6 dtk untuk tanpa edge).

Catatan: satu case sintetis awal (300 source, reach ~4,2 juta) butuh
2,49–2,66 dtk — case itu MELANGGAR batas reach 160.000 di aturan, jadi
bukan bentuk hidden test yang valid; tidak dikejar lebih jauh.

## Repo

- Git lokal: init + commit di direktori entri (tanpa gh, tanpa push).
- Commit kode: c539e40 (berisi main.py, README, LICENSE, owner.json,
  STATUS.md). HEAD final = commit di bawah ini, hanya menambah baris SHA
  ini di STATUS.md; submit memakai HEAD.
- File yang di-commit: main.py, README.md, LICENSE, .makefun/owner.json,
  STATUS.md. Direktori kit/ TIDAK di-commit (dicek via git ls-files).
- README: tiga badge live make.fun + footer referral ?ref=aa4mcy45.
- .makefun/owner.json: {"wallet":"GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux"}

## SIAP SUBMIT — menunggu agen utama

Entri dibangun, teruji lokal (grade-local 100/100), repo lokal ter-commit.
Yang belum: repo GitHub publik + About (koordinator), bundle transkrip,
kit check, dan submit oleh agen utama. TIDAK ADA submit yang dilakukan
di sesi ini.
