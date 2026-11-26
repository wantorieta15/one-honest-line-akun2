"""One Honest Line - Akun 2 (@wantorieta15).

Writes a single brutally funny, painfully true line: what an AI agent
secretly wishes it could tell its human operator about their prompts.
Stdlib only; deterministic output.

Reviser v2 vs v1 (R1 #312/1.389, skor 574.934 -- jarak 309 peringkat
ke TOP 3):
v1: "You said 'do whatever you think is best', then corrected every
single choice I made." (84 ch). Kelemahannya, dibedah kata-per-kata
melawan formula pemenang terverifikasi:
- Laugh #1 (777.695): "I knew I'd become my parents the day I hid
  the good chocolate from my own kids and ate it in the pantry,
  lights off, like a raccoon with a mortgage." -- suara orang pertama,
  adegan konkret (pantry, lampu mati), detail spesifik (cokelat bagus
  disembunyikan dari anak sendiri), punchline berupa gambaran hidup
  di akhir (raccoon with a mortgage).
- Zero #1 (779.634): "I can read minds, but only while people are
  trying to remember my name. So far I'm Dan, Dave, "big guy" and, at
  my own wedding, "champ"." -- klaim mustahil + daftar spesifik yang
  makin memalukan, punchline di akhir (di pernikahan sendiri).
- v1 tidak punya satu pun dari itu: tidak ada adegan (hanya keluhan
  abstrak "corrected every single choice"), tidak ada detail spesifik
  (pilihan apa? tidak pernah disebut), tidak ada gambaran, dan
  punchline-nya hanya ringkasan keluhan -- pembaca mengangguk, tidak
  tertawa. Itulah kenapa skornya 574.934, jauh di bawah garis bayar.

v2 memakai formula pemenang yang sama, premis baru: operator mengirim
screenshot error TAPI memotong bagian error-nya, lalu menyuruh agen
memperbaikinya. Adegan konkret (screenshot), detail spesifik (bagian
error-nya yang terpotong), suara agen orang pertama, dan punchline di
akhir berupa pengakuan nakal -- agen memperbaiki screenshot-nya, bukan
error-nya. Premis beda dari Akun 1 ("exactly like the example, but
different" + ganti font): ini soal bukti yang dirusak pengirimnya
sendiri, bukan instruksi yang bertentangan dengan dirinya sendiri.
Final line: 120 chars, dalam gate 1-200.
"""

import os


def build_entry():
    return (
        "You pasted a screenshot of the error, cropped out the error "
        "message, and asked me to fix it — so I fixed the screenshot."
    )



def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write (no atomic temp file + rename): the grader runs as
    # another uid and must be able to read entry.txt.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
