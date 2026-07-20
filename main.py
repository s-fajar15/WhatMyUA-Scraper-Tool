"""
==========================================
        whatmyua-scraper-tool
==========================================
Author      : s.fajar15
Version     : 1.0
Created     : 2026
License     : MIT (Free for personal use)

Description :
- Scraping user-agent list
- Device explorer from whatmyuseragent.com

NOTE:
This tool is for educational purposes only.
==========================================
"""

import requests, os, re, json, time
from bs4 import BeautifulSoup
from datetime import datetime

TANGGAL = datetime.now().strftime("%d-%m-%Y")
Headers = {
    'User-Agent': "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36",
    'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    'Accept-Language': "id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7",
}

class EksplorasiUA:

    def __init__(self):
        self.headers = Headers
        self.favorit = []

    def tampilkan_spanduk(self):
        os.system("clear")
        print("\n\n\t [ WhatMyUA Scraper Tool ]")
        print("\t       Code By Kyjar\n")

    def tampilkan_kemajuan(self, saat_ini, total):
        panjang_bar = 25
        terisi = int(panjang_bar * saat_ini / total)
        bar = "█" * terisi + "-" * (panjang_bar - terisi)
        print(f"\r-> Progress: [{bar}] {saat_ini}/{total}", end="")

    def ekstrak_model(self, ua):
        pola = [
            r'Android [^;]+;\s*(?:[a-zA-Z]{2}-[a-zA-Z]{2};\s*)?([^;]+?)\s+Build/',
            r'Android [^;]+;\s*(SAMSUNG\s+[^\);]+)',
            r'Android [^;]+;\s*(?:[a-zA-Z]{2}-[a-zA-Z]{2};\s*)?([^;\)]+)\)'
        ]
        for p in pola:
            m = re.search(p, ua, re.IGNORECASE)
            if m:
                return m.group(1).strip()
        return "Unknown"

    def simpan_berkas(self, data, nama):
        folder = "UseragentScraper"
        os.makedirs(folder, exist_ok=True)
        txt = os.path.join(folder, f"{nama}.txt")
        js = os.path.join(folder, f"{nama}.json")
        with open(txt, "a", encoding="utf-8") as f:
            for i in data:
                f.write(i + "\n")
        with open(js, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"\n-> Tersimpan: {txt}")

    def menu_utama(self):
        self.tampilkan_spanduk()
        print("1. Cari Device")
        print("2. Favorites")
        print("3. Stats")
        print("4. Exit")
        pilihan = input("\n-> Pilih: ")
        if pilihan == "1":
            self.cari_perangkat()
        elif pilihan == "2":
            self.tampilkan_favorit()
        elif pilihan == "3":
            self.statistik()
        else:
            exit()

    def cari_perangkat(self):
        self.tampilkan_spanduk()
        q = input("-> Masukkan device: ")
        self.daftar_perangkat(q)

    def statistik(self):
        self.tampilkan_spanduk()
        print("-> Status Tool Aktif")
        print("-> Favorites:", len(self.favorit))
        input("\n-> Enter...")
        self.menu_utama()

    def tampilkan_favorit(self):
        self.tampilkan_spanduk()
        print("\n-> FAVORITES\n")
        for i, ua in enumerate(self.favorit, 1):
            print(f"-> {i}. {ua}")
        input("\n-> Enter...")
        self.menu_utama()

    def daftar_perangkat(self, perangkat):
        try:
            r = requests.Session()
            r.headers.update(self.headers)
            res = r.get(f"https://whatmyuseragent.com/device/{perangkat}")
            soup = BeautifulSoup(res.text, "html.parser")
            items = soup.find_all("li", class_="list-group-item")
            links = [i.find("a")["href"] for i in items if i.find("a")]
            self.tampilkan_spanduk()
            print("\n-> DAFTAR DEVICE\n")
            tab, width = 2, 45
            total = len(links)
            for i in range(0, total, tab):
                row = links[i:i+tab]
                line = ""
                for j, link in enumerate(row, i + 1):
                    text = link.replace("/device/", "")
                    line += f"-> {j:2}. {text}".ljust(width)
                print(line)
            pilih = int(input("\n-> Pilih nomor: "))
            self.ambil_perangkat(links[pilih - 1])
        except Exception as e:
            print("Error:", e)

    def paginasi(self, data, halaman=1, per_halaman=10):
        mulai = (halaman - 1) * per_halaman
        akhir = mulai + per_halaman
        return data[mulai:akhir], len(data)

    def ambil_perangkat(self, url):
        try:
            r = requests.Session()
            r.headers.update(self.headers)
            res = r.get(f"https://whatmyuseragent.com{url}")
            soup = BeautifulSoup(res.text, "html.parser")
            items = soup.find_all("td", class_="small")
            models = {}
            total = len(items)
            print("\n-> Mengambil data...\n")
            for i, it in enumerate(items, 1):
                self.tampilkan_kemajuan(i, total)
                ua = it.get_text(strip=True)
                if "Mozilla" in ua:
                    m = self.ekstrak_model(ua)
                    models.setdefault(m, []).append(ua)
            print("\n")
            model_list = list(models.keys())
            self.tampilkan_spanduk()
            print("\n-> MODEL TERDETEKSI\n")
            tab = 2
            width = 45
            for i in range(0, len(model_list), tab):
                row = model_list[i:i+tab]
                line = ""
                for j, m in enumerate(row, i + 1):
                    line += f"-> {j:2}. {m}".ljust(width)
                print(line)
            semua_ua = []
            for v in models.values():
                semua_ua.extend(v)
            halaman = 1
            per_halaman = 10
            while True:
                self.tampilkan_spanduk()
                print("\n-> USERAGENT LIST (PAGINATION)\n")
                chunk, total_data = self.paginasi(semua_ua, halaman, per_halaman)
                for i, ua in enumerate(chunk, (halaman - 1) * per_halaman + 1):
                    print(f"-> {i}. {ua}")
                print("\n1. Next Page")
                print("2. Prev Page")
                print("3. Pilih Useragent")
                print("4. Favorite semua")
                print("5. Export")
                print("6. Menu")
                c = input("\n-> Pilih: ")
                if c == "1":
                    if halaman * per_halaman < len(semua_ua):
                        halaman += 1
                elif c == "2":
                    if halaman > 1:
                        halaman -= 1
                elif c == "3":
                    pick = input("-> Pilih (contoh 1,2,3): ")
                    terpilih = []
                    for x in pick.split(","):
                        x = x.strip()
                        if x.isdigit():
                            idx = int(x) - 1
                            if 0 <= idx < len(semua_ua):
                                terpilih.append(semua_ua[idx])
                    if terpilih:
                        self.simpan_berkas(terpilih, "terpilih")
                elif c == "4":
                    self.favorit.extend(semua_ua)
                    print("-> Semua ditambahkan ke favorites")
                    time.sleep(1)
                elif c == "5":
                    self.simpan_berkas(semua_ua, "ekspor")
                else:
                    self.menu_utama()
                    return
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    EksplorasiUA().menu_utama()
    