"""One Perfect Dish: Rendang Sapi Padang.

Writes one concrete Indonesian recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic, standard library only, no network, no file reads.
"""

import os

RECIPE = """RENDANG SAPI PADANG (Minangkabau, 4 porsi)
Daging sapi 500 g, potong dadu 4 cm. Santan kental 400 ml dari 1 butir kelapa. Bumbu halus: 8 bawang merah, 4 bawang putih, 5 cabai merah, 3 cm kunyit, 2 cm jahe, 3 cm lengkuas. 2 batang serai (geprek), 3 daun jeruk, 1 daun kunyit, 2 buah asam kandis, 1 sdt garam, 1 sdt gula merah.
1. Tumis bumbu halus dengan 2 sdm minyak, api sedang, 5 menit sampai harum dan berminyak.
2. Masukkan serai, daun jeruk, dan daun kunyit; aduk 1 menit.
3. Masukkan daging, aduk sampai berubah warna.
4. Tuang santan, api kecil, masak 3 jam sambil sesekali diaduk sampai santan menyusut dan tidak pecah.
5. Tanda matang: daging empuk, kuah kering kecokelatan, minyak kemerahan keluar.
Sajikan hangat dengan nasi putih. Aromanya gurih rempah, pedas hangat, daging lembut berserat dan berminyak harum - rendang sejati yang makin enak keesokan hari."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
