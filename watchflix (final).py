"""
WATCHFLIX - Aplikasi Pengelolaan Koleksi, Rating, dan Riwayat Tontonan Film
Tugas Akhir Praktikum Pemrograman Dasar 2026

Modul yang diterapkan:
  Modul 1 : variabel, list, tipe data   -> daftar_film, atribut Film, konstanta
  Modul 2 : pengkondisian               -> validasi_film(), cari_film(), dll
  Modul 3 : perulangan                  -> hitung_statistik(), cari_film(), isi_tabel()
  Modul 4 : function & method           -> muat_data(), simpan_data(), dll
  Modul 5 : OOP 1                       -> class Film, class WatchflixApp
  Modul 8 : GUI                         -> seluruh tampilan Tkinter

Cara menjalankan:  python watchflix.py
"""

import json
import os
import shutil
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

# =====================================================================
# 1. KONSTANTA (Modul 1: variabel dan tipe data)
# =====================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DATA = os.path.join(BASE_DIR, "films.json")

GENRES = ["Action", "Animation", "Comedy", "Drama", "Fantasy",
          "Horror", "Romance", "Sci-Fi", "Thriller", "Documentary"]
STATUSES = ["Belum Ditonton", "Sedang Ditonton", "Selesai"]
TIPE = ["Film", "Serial"]

# Warna tema (dark + burgundy + gold)
BG = "#141414"
SIDEBAR = "#0d0d0d"
PANEL = "#1c1c1c"
CARD = "#262626"
ACCENT = "#9b1b30"
ACCENT_HOVER = "#b8233c"
GOLD = "#d4af37"
TEXT = "#f2f2f2"
MUTED = "#9a9a9a"
FONT = "Segoe UI"


# =====================================================================
# 2. CLASS FILM (Modul 5: OOP 1)
# =====================================================================
class Film:
    """Satu objek Film mewakili satu film atau serial di koleksi."""

    def __init__(self, judul, genre, tahun, durasi, rating, status,
                 sinopsis, poster="", tipe="Film", episode=0):
        self.judul = judul
        self.genre = genre
        self.tahun = tahun          # int
        self.tipe = tipe            # "Film" atau "Serial"
        self.durasi = durasi        # int (menit), dipakai jika tipe Film
        self.episode = episode      # int (jumlah episode), dipakai jika tipe Serial
        self.rating = rating        # int 0-10 (0 = belum dinilai)
        self.status = status        # salah satu dari STATUSES
        self.sinopsis = sinopsis
        self.poster = poster        # path gambar (opsional)

    def to_dict(self):
        """Mengubah objek Film menjadi dictionary agar bisa disimpan ke JSON."""
        return {
            "judul": self.judul,
            "genre": self.genre,
            "tahun": self.tahun,
            "tipe": self.tipe,
            "durasi": self.durasi,
            "episode": self.episode,
            "rating": self.rating,
            "status": self.status,
            "sinopsis": self.sinopsis,
            "poster": self.poster,
        }


# =====================================================================
# 3. FUNCTION (Modul 4) - logika program, terpisah dari GUI
# =====================================================================
def data_contoh():
    """Mengembalikan list berisi film dan serial contoh."""
    return [
        Film("Interstellar", "Sci-Fi", 2014, 169, 9, "Selesai",
             "Sekelompok astronaut menembus lubang cacing untuk mencari planet baru bagi umat manusia.",
             "assets/posters/interstellar.png"),
        Film("Inception", "Sci-Fi", 2010, 148, 9, "Selesai",
             "Seorang pencuri ide masuk ke dalam mimpi orang lain untuk menanamkan sebuah gagasan."),
        Film("The Batman", "Action", 2022, 176, 8, "Selesai",
             "Batman menyelidiki serangkaian pembunuhan yang membongkar korupsi di Gotham."),
        Film("Your Name", "Animation", 2016, 106, 9, "Selesai",
             "Dua remaja yang tidak saling kenal tiba-tiba bertukar tubuh dan saling mencari."),
        Film("The Grand Budapest Hotel", "Comedy", 2014, 99, 0, "Belum Ditonton",
             "Petualangan seorang concierge hotel dan lobby boy dalam kasus pencurian lukisan berharga."),
        Film("Spirited Away", "Animation", 2001, 125, 10, "Selesai",
             "Seorang gadis terjebak di dunia roh dan harus bekerja di pemandian untuk menyelamatkan orang tuanya."),
        Film("Parasite", "Thriller", 2019, 132, 0, "Sedang Ditonton",
             "Keluarga miskin perlahan menyusup ke kehidupan keluarga kaya dengan konsekuensi tak terduga."),
        Film("Little Women", "Drama", 2019, 135, 0, "Belum Ditonton",
             "Kisah empat saudari March yang mengejar mimpi masing-masing di tengah perubahan zaman."),
        Film("Spider-Man: Into the Spider-Verse", "Animation", 2018, 117, 9, "Selesai",
             "Miles Morales bertemu para Spider-Man dari dimensi lain dan belajar menjadi pahlawan."),
        Film("The Truman Show", "Drama", 1998, 103, 0, "Sedang Ditonton",
             "Seorang pria mulai sadar bahwa seluruh hidupnya adalah acara televisi yang disiarkan."),
        Film("The Hunger Games", "Action", 2012, 142, 0, "Belum Ditonton",
             "Katniss Everdeen menggantikan adiknya dalam turnamen maut yang disiarkan televisi, di mana peserta harus bertarung sampai tersisa satu pemenang.",
             "assets/posters/hunger-games.png"),
        Film("Stranger Things", "Sci-Fi", 2016, 0, 0, "Belum Ditonton",
             "Hilangnya seorang anak memunculkan eksperimen rahasia dan seorang gadis berkekuatan aneh di kota kecil Hawkins.",
             "assets/posters/stranger-things.png", "Serial", 8),
    ]


def simpan_data(daftar_film):
    """Menyimpan seluruh list Film ke file JSON."""
    data = []
    for film in daftar_film:
        data.append(film.to_dict())
    with open(FILE_DATA, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def muat_data():
    """Membaca file JSON dan mengubahnya menjadi list Film.
    Jika file belum ada (atau rusak), pakai data contoh."""
    if not os.path.exists(FILE_DATA):
        daftar = data_contoh()
        simpan_data(daftar)
        return daftar

    try:
        with open(FILE_DATA, "r", encoding="utf-8") as f:
            isi = json.load(f)
        daftar = []
        for d in isi:
            daftar.append(Film(d["judul"], d["genre"], d["tahun"], d["durasi"],
                               d["rating"], d["status"], d["sinopsis"],
                               d.get("poster", ""), d.get("tipe", "Film"),
                               d.get("episode", 0)))
        return daftar
    except (json.JSONDecodeError, KeyError, OSError):
        print("File films.json bermasalah, memakai data contoh.")
        return data_contoh()


def validasi_film(judul, genre, tahun, durasi, rating, status,
                  daftar_film, indeks_edit=None, poster="",
                  tipe="Film", episode=""):
    """Memeriksa input form. Mengembalikan pesan error, atau "" jika valid."""
    if judul.strip() == "":
        return "Judul tidak boleh kosong."
    if genre not in GENRES:
        return "Pilih genre terlebih dahulu."
    if not tahun.isdigit() or not (1888 <= int(tahun) <= 2100):
        return "Tahun harus berupa angka (1888 - 2100)."
    if tipe not in TIPE:
        return "Pilih tipe: Film atau Serial."
    if tipe == "Film":
        if not durasi.isdigit() or int(durasi) <= 0:
            return "Durasi harus berupa angka lebih dari 0 (menit)."
    else:
        if not episode.isdigit() or int(episode) <= 0:
            return "Jumlah episode harus berupa angka lebih dari 0."
    if not rating.isdigit() or not (0 <= int(rating) <= 10):
        return "Rating harus berupa angka 0 - 10 (0 = belum dinilai)."
    if status not in STATUSES:
        return "Pilih status tontonan."
    if status == "Belum Ditonton" and int(rating) > 0:
        return "Film yang belum ditonton belum bisa diberi rating."

    # cek poster (boleh kosong)
    if poster != "":
        ekstensi = os.path.splitext(poster)[1].lower()
        if ekstensi != ".png" and ekstensi != ".gif":
            return "Poster harus berformat PNG atau GIF."
        if not os.path.exists(os.path.join(BASE_DIR, poster)):
            return "File poster tidak ditemukan."

    # cek duplikat judul
    for i in range(len(daftar_film)):
        if i != indeks_edit and daftar_film[i].judul.lower() == judul.strip().lower():
            return "Film dengan judul tersebut sudah ada di koleksi."
    return ""


def buat_nama_file(judul, path_asli):
    """Membuat nama file poster dari judul film. Contoh: 'The Batman' -> 'the-batman.png'"""
    ekstensi = os.path.splitext(path_asli)[1].lower()
    sumber = judul.strip().lower()
    if sumber == "":
        sumber = os.path.splitext(os.path.basename(path_asli))[0].lower()

    nama = ""
    for huruf in sumber:
        if huruf.isalnum():
            nama = nama + huruf
        elif nama != "" and not nama.endswith("-"):
            nama = nama + "-"

    nama = nama.strip("-")
    if nama == "":
        nama = "poster"
    return nama + ekstensi


def salin_poster(poster, judul):
    """Jika poster dipilih dari luar folder project (path lengkap), salin ke
    assets/posters dan kembalikan path relatif. Jika tidak, kembalikan apa adanya."""
    if poster == "" or not os.path.isabs(poster):
        return poster

    folder = os.path.join(BASE_DIR, "assets", "posters")
    os.makedirs(folder, exist_ok=True)
    nama = buat_nama_file(judul, poster)
    tujuan = os.path.join(folder, nama)

    if os.path.normcase(os.path.abspath(poster)) != os.path.normcase(os.path.abspath(tujuan)):
        shutil.copy(poster, tujuan)
    return "assets/posters/" + nama


def format_durasi(film, singkat=False):
    """Film -> '142 menit', Serial -> '8 episode'. singkat=True untuk tabel."""
    if film.tipe == "Serial":
        if singkat:
            return "%d eps" % film.episode
        return "%d episode" % film.episode
    if singkat:
        return "%d mnt" % film.durasi
    return "%d menit" % film.durasi


def hitung_statistik(daftar_film):
    """Menghitung statistik untuk Dashboard."""
    stat = {"total": len(daftar_film), "Selesai": 0,
            "Sedang Ditonton": 0, "Belum Ditonton": 0, "rata": 0}
    jumlah_rating = 0
    total_rating = 0

    for film in daftar_film:
        stat[film.status] = stat[film.status] + 1
        if film.rating > 0:
            total_rating = total_rating + film.rating
            jumlah_rating = jumlah_rating + 1

    if jumlah_rating > 0:
        stat["rata"] = total_rating / jumlah_rating
    return stat


def cari_film(daftar_film, kata, genre, status):
    """Mengembalikan list (indeks, film) yang cocok dengan pencarian dan filter."""
    hasil = []
    for i in range(len(daftar_film)):
        film = daftar_film[i]
        cocok = True
        if kata.lower() not in film.judul.lower():
            cocok = False
        if genre != "Semua" and film.genre != genre:
            cocok = False
        if status != "Semua" and film.status != status:
            cocok = False
        if cocok:
            hasil.append((i, film))
    return hasil


# =====================================================================
# 4. CLASS WATCHFLIXAPP (Modul 5 + Modul 8: GUI)
# =====================================================================
class WatchflixApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Watchflix")
        self.root.geometry("1150x700")
        self.root.minsize(1000, 620)
        self.root.configure(bg=BG)

        self.daftar_film = muat_data()   # list berisi objek Film
        self.poster_img = None           # simpan gambar agar tidak hilang
        self.form = {}                   # menyimpan widget form tambah/edit
        self.form_window = None

        self.atur_style()
        self.buat_layout()
        self.buat_halaman_dashboard()
        self.buat_halaman_collection()
        self.tampilkan_halaman("dashboard")

    # ---------------------------------------------------------- STYLE
    def atur_style(self):
        """Mengatur warna widget ttk (tabel, combobox, progress bar)."""
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Treeview", background=PANEL, fieldbackground=PANEL,
                        foreground=TEXT, rowheight=30, borderwidth=0,
                        font=(FONT, 10))
        style.configure("Treeview.Heading", background=CARD, foreground=GOLD,
                        relief="flat", font=(FONT, 10, "bold"))
        style.map("Treeview", background=[("selected", ACCENT)],
                  foreground=[("selected", "white")])
        style.map("Treeview.Heading", background=[("active", CARD)])

        style.configure("TCombobox", fieldbackground=CARD, background=CARD,
                        foreground=TEXT, arrowcolor=TEXT, bordercolor=CARD,
                        lightcolor=CARD, darkcolor=CARD)
        style.map("TCombobox", fieldbackground=[("readonly", CARD)],
                  foreground=[("readonly", TEXT)],
                  selectbackground=[("readonly", CARD)],
                  selectforeground=[("readonly", TEXT)])
        self.root.option_add("*TCombobox*Listbox.background", CARD)
        self.root.option_add("*TCombobox*Listbox.foreground", TEXT)
        self.root.option_add("*TCombobox*Listbox.selectBackground", ACCENT)

        style.configure("Wf.Horizontal.TProgressbar", troughcolor=CARD,
                        background=ACCENT, bordercolor=PANEL,
                        lightcolor=ACCENT, darkcolor=ACCENT)
        style.configure("Vertical.TScrollbar", background=CARD,
                        troughcolor=PANEL, arrowcolor=TEXT, bordercolor=PANEL)

    def buat_tombol(self, parent, teks, perintah, warna=ACCENT):
        """Membuat tombol dengan gaya yang seragam."""
        tombol = tk.Button(parent, text=teks, command=perintah, bg=warna,
                           fg="white", activebackground=ACCENT_HOVER,
                           activeforeground="white", relief="flat",
                           font=(FONT, 10, "bold"), padx=14, pady=6,
                           cursor="hand2", borderwidth=0)
        return tombol

    # --------------------------------------------------------- LAYOUT
    def buat_layout(self):
        """Sidebar di kiri dan area konten di kanan."""
        sidebar = tk.Frame(self.root, bg=SIDEBAR, width=210)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="WATCHFLIX", bg=SIDEBAR, fg=ACCENT_HOVER,
                 font=(FONT, 20, "bold")).pack(pady=(28, 4))
        tk.Label(sidebar, text="Personal Movie Library", bg=SIDEBAR, fg=MUTED,
                 font=(FONT, 9)).pack(pady=(0, 30))

        self.btn_dashboard = tk.Button(
            sidebar, text="  Dashboard", anchor="w", bg=SIDEBAR, fg=TEXT,
            activebackground=ACCENT, activeforeground="white", relief="flat",
            font=(FONT, 11), padx=20, pady=10, borderwidth=0, cursor="hand2",
            command=self.buka_dashboard)
        self.btn_dashboard.pack(fill="x")

        self.btn_collection = tk.Button(
            sidebar, text="  My Collection", anchor="w", bg=SIDEBAR, fg=TEXT,
            activebackground=ACCENT, activeforeground="white", relief="flat",
            font=(FONT, 11), padx=20, pady=10, borderwidth=0, cursor="hand2",
            command=self.buka_collection)
        self.btn_collection.pack(fill="x")

        self.konten = tk.Frame(self.root, bg=BG)
        self.konten.pack(side="left", fill="both", expand=True)

        self.page_dashboard = tk.Frame(self.konten, bg=BG)
        self.page_collection = tk.Frame(self.konten, bg=BG)

    def buka_dashboard(self):
        self.tampilkan_halaman("dashboard")

    def buka_collection(self):
        self.tampilkan_halaman("collection")

    def tampilkan_halaman(self, nama):
        """Menampilkan satu halaman dan menyembunyikan yang lain."""
        self.page_dashboard.pack_forget()
        self.page_collection.pack_forget()
        self.btn_dashboard.config(bg=SIDEBAR)
        self.btn_collection.config(bg=SIDEBAR)

        if nama == "dashboard":
            self.isi_dashboard()
            self.page_dashboard.pack(fill="both", expand=True, padx=30, pady=24)
            self.btn_dashboard.config(bg=ACCENT)
        else:
            self.isi_tabel()
            self.page_collection.pack(fill="both", expand=True, padx=30, pady=24)
            self.btn_collection.config(bg=ACCENT)

    # ------------------------------------------------------ DASHBOARD
    def buat_halaman_dashboard(self):
        tk.Label(self.page_dashboard, text="Dashboard", bg=BG, fg=TEXT,
                 font=(FONT, 22, "bold")).pack(anchor="w")
        tk.Label(self.page_dashboard, text="Ringkasan koleksi film kamu",
                 bg=BG, fg=MUTED, font=(FONT, 10)).pack(anchor="w", pady=(0, 18))

        # frame ini dikosongkan dan diisi ulang setiap kali data berubah
        self.dash_isi = tk.Frame(self.page_dashboard, bg=BG)
        self.dash_isi.pack(fill="both", expand=True)

    def buat_kartu(self, parent, judul, nilai, kolom, warna=TEXT):
        kartu = tk.Frame(parent, bg=CARD, padx=18, pady=14)
        kartu.grid(row=0, column=kolom, sticky="nsew", padx=6)
        tk.Label(kartu, text=nilai, bg=CARD, fg=warna,
                 font=(FONT, 26, "bold")).pack(anchor="w")
        tk.Label(kartu, text=judul, bg=CARD, fg=MUTED,
                 font=(FONT, 10)).pack(anchor="w")

    def isi_dashboard(self):
        # hapus isi lama
        for widget in self.dash_isi.winfo_children():
            widget.destroy()

        stat = hitung_statistik(self.daftar_film)

        # --- baris kartu statistik
        baris_kartu = tk.Frame(self.dash_isi, bg=BG)
        baris_kartu.pack(fill="x")
        for k in range(5):
            baris_kartu.columnconfigure(k, weight=1, uniform="kartu")

        if stat["rata"] > 0:
            teks_rata = "%.1f" % stat["rata"]
        else:
            teks_rata = "-"

        self.buat_kartu(baris_kartu, "Total Film", str(stat["total"]), 0)
        self.buat_kartu(baris_kartu, "Selesai", str(stat["Selesai"]), 1, "#4caf50")
        self.buat_kartu(baris_kartu, "Sedang Ditonton", str(stat["Sedang Ditonton"]), 2, "#ffb300")
        self.buat_kartu(baris_kartu, "Belum Ditonton", str(stat["Belum Ditonton"]), 3, MUTED)
        self.buat_kartu(baris_kartu, "Rata-rata Rating", teks_rata, 4, GOLD)

        # --- bagian bawah: statistik status (kiri) dan recently added (kanan)
        bawah = tk.Frame(self.dash_isi, bg=BG)
        bawah.pack(fill="both", expand=True, pady=(22, 0))
        bawah.columnconfigure(0, weight=1, uniform="bawah")
        bawah.columnconfigure(1, weight=1, uniform="bawah")

        kiri = tk.Frame(bawah, bg=CARD, padx=20, pady=18)
        kiri.grid(row=0, column=0, sticky="nsew", padx=6)
        tk.Label(kiri, text="Statistik Status Tontonan", bg=CARD, fg=GOLD,
                 font=(FONT, 12, "bold")).pack(anchor="w", pady=(0, 12))

        maksimal = stat["total"]
        if maksimal == 0:
            maksimal = 1
        for status in STATUSES:
            baris = tk.Frame(kiri, bg=CARD)
            baris.pack(fill="x", pady=6)
            tk.Label(baris, text=status, bg=CARD, fg=TEXT, width=16,
                     anchor="w", font=(FONT, 10)).pack(side="left")
            bar = ttk.Progressbar(baris, style="Wf.Horizontal.TProgressbar",
                                  maximum=maksimal, value=stat[status])
            bar.pack(side="left", fill="x", expand=True, padx=8)
            tk.Label(baris, text=str(stat[status]), bg=CARD, fg=MUTED,
                     width=3, font=(FONT, 10)).pack(side="left")

        kanan = tk.Frame(bawah, bg=CARD, padx=20, pady=18)
        kanan.grid(row=0, column=1, sticky="nsew", padx=6)
        tk.Label(kanan, text="Baru Ditambahkan", bg=CARD, fg=GOLD,
                 font=(FONT, 12, "bold")).pack(anchor="w", pady=(0, 12))

        terbaru = self.daftar_film[-5:]   # 5 film terakhir
        terbaru.reverse()                 # yang paling baru di atas
        if len(terbaru) == 0:
            tk.Label(kanan, text="Belum ada film.", bg=CARD, fg=MUTED,
                     font=(FONT, 10)).pack(anchor="w")
        for film in terbaru:
            teks = "%s (%d)  -  %s" % (film.judul, film.tahun, film.status)
            tk.Label(kanan, text=teks, bg=CARD, fg=TEXT, anchor="w",
                     font=(FONT, 10)).pack(fill="x", pady=3)

    # ----------------------------------------------------- COLLECTION
    def buat_halaman_collection(self):
        halaman = self.page_collection

        tk.Label(halaman, text="My Collection", bg=BG, fg=TEXT,
                 font=(FONT, 22, "bold")).pack(anchor="w")
        self.lbl_jumlah = tk.Label(halaman, text="", bg=BG, fg=MUTED,
                                   font=(FONT, 10))
        self.lbl_jumlah.pack(anchor="w", pady=(0, 12))

        # --- toolbar: cari + filter
        toolbar = tk.Frame(halaman, bg=BG)
        toolbar.pack(fill="x", pady=(0, 10))

        tk.Label(toolbar, text="Cari:", bg=BG, fg=MUTED,
                 font=(FONT, 10)).pack(side="left")
        self.var_cari = tk.StringVar()
        entry_cari = tk.Entry(toolbar, textvariable=self.var_cari, width=24,
                              bg=CARD, fg=TEXT, insertbackground=TEXT,
                              relief="flat", font=(FONT, 10))
        entry_cari.pack(side="left", padx=(6, 14), ipady=4)
        self.var_cari.trace_add("write", self.saat_filter_berubah)

        tk.Label(toolbar, text="Genre:", bg=BG, fg=MUTED,
                 font=(FONT, 10)).pack(side="left")
        self.var_genre = tk.StringVar(value="Semua")
        cb_genre = ttk.Combobox(toolbar, textvariable=self.var_genre,
                                values=["Semua"] + GENRES, state="readonly",
                                width=12)
        cb_genre.pack(side="left", padx=(6, 14))
        cb_genre.bind("<<ComboboxSelected>>", self.saat_filter_berubah)

        tk.Label(toolbar, text="Status:", bg=BG, fg=MUTED,
                 font=(FONT, 10)).pack(side="left")
        self.var_status = tk.StringVar(value="Semua")
        cb_status = ttk.Combobox(toolbar, textvariable=self.var_status,
                                 values=["Semua"] + STATUSES, state="readonly",
                                 width=15)
        cb_status.pack(side="left", padx=6)
        cb_status.bind("<<ComboboxSelected>>", self.saat_filter_berubah)

        # tombol aksi (di kanan)
        self.buat_tombol(toolbar, "Hapus", self.hapus_film,
                         "#5a1a1a").pack(side="right", padx=(6, 0))
        self.buat_tombol(toolbar, "Edit", self.edit_film,
                         "#3a3a3a").pack(side="right", padx=(6, 0))
        self.buat_tombol(toolbar, "+ Tambah Film",
                         self.tambah_film).pack(side="right", padx=(6, 0))

        # --- isi: tabel (kiri) + panel detail (kanan)
        isi = tk.Frame(halaman, bg=BG)
        isi.pack(fill="both", expand=True)

        frame_tabel = tk.Frame(isi, bg=PANEL)
        frame_tabel.pack(side="left", fill="both", expand=True)

        kolom = ("judul", "genre", "tahun", "durasi", "rating", "status")
        self.tabel = ttk.Treeview(frame_tabel, columns=kolom, show="headings",
                                  selectmode="browse")
        judul_kolom = ["Judul", "Genre", "Tahun", "Durasi", "Rating", "Status"]
        lebar = [230, 90, 60, 70, 60, 120]
        for i in range(len(kolom)):
            self.tabel.heading(kolom[i], text=judul_kolom[i])
            if kolom[i] in ("tahun", "durasi", "rating"):
                self.tabel.column(kolom[i], width=lebar[i], anchor="center")
            else:
                self.tabel.column(kolom[i], width=lebar[i], anchor="w")

        scroll = ttk.Scrollbar(frame_tabel, orient="vertical",
                               command=self.tabel.yview)
        self.tabel.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.tabel.pack(side="left", fill="both", expand=True)

        self.tabel.bind("<<TreeviewSelect>>", self.tampilkan_detail)
        self.tabel.bind("<Double-1>", lambda event: self.edit_film())

        # panel detail
        detail = tk.Frame(isi, bg=CARD, width=290, padx=16, pady=16)
        detail.pack(side="left", fill="y", padx=(12, 0))
        detail.pack_propagate(False)

        kotak_poster = tk.Frame(detail, bg=PANEL, width=200, height=280)
        kotak_poster.pack()
        kotak_poster.pack_propagate(False)
        self.lbl_poster = tk.Label(kotak_poster, bg=PANEL, fg=GOLD)
        self.lbl_poster.pack(fill="both", expand=True)

        self.lbl_d_judul = tk.Label(detail, text="", bg=CARD, fg=TEXT,
                                    font=(FONT, 14, "bold"), wraplength=250,
                                    justify="left")
        self.lbl_d_judul.pack(anchor="w", pady=(12, 2))
        self.lbl_d_info = tk.Label(detail, text="", bg=CARD, fg=MUTED,
                                   font=(FONT, 9), wraplength=250,
                                   justify="left")
        self.lbl_d_info.pack(anchor="w")
        self.lbl_d_rating = tk.Label(detail, text="", bg=CARD, fg=GOLD,
                                     font=(FONT, 12, "bold"))
        self.lbl_d_rating.pack(anchor="w", pady=(6, 0))
        self.lbl_d_status = tk.Label(detail, text="", bg=CARD, fg=TEXT,
                                     font=(FONT, 10))
        self.lbl_d_status.pack(anchor="w")
        self.lbl_d_sinopsis = tk.Label(detail, text="", bg=CARD, fg=TEXT,
                                       font=(FONT, 9), wraplength=250,
                                       justify="left")
        self.lbl_d_sinopsis.pack(anchor="w", pady=(10, 0))

    def saat_filter_berubah(self, *args):
        """Dipanggil setiap kali kolom cari atau filter berubah."""
        self.isi_tabel()

    def isi_tabel(self):
        """Mengisi tabel sesuai kata pencarian dan filter."""
        for item in self.tabel.get_children():
            self.tabel.delete(item)

        hasil = cari_film(self.daftar_film, self.var_cari.get(),
                          self.var_genre.get(), self.var_status.get())

        for indeks, film in hasil:
            if film.rating > 0:
                teks_rating = str(film.rating)
            else:
                teks_rating = "-"
            self.tabel.insert("", "end", iid=str(indeks), values=(
                film.judul, film.genre, film.tahun,
                format_durasi(film, True), teks_rating, film.status))

        self.lbl_jumlah.config(text="Menampilkan %d dari %d film" % (
            len(hasil), len(self.daftar_film)))
        self.tampilkan_detail()

    def ambil_indeks_terpilih(self):
        """Mengembalikan indeks film yang dipilih di tabel, atau None."""
        pilihan = self.tabel.selection()
        if len(pilihan) == 0:
            return None
        return int(pilihan[0])

    def muat_poster(self, path):
        """Memuat poster (PNG/GIF) dan mengecilkannya. None jika gagal."""
        if path == "":
            return None
        path_lengkap = os.path.join(BASE_DIR, path)
        if not os.path.exists(path_lengkap):
            return None
        try:
            gambar = tk.PhotoImage(file=path_lengkap)
            faktor = max(1, (gambar.width() + 199) // 200,
                         (gambar.height() + 279) // 280)
            return gambar.subsample(faktor)
        except tk.TclError:
            return None

    def tampilkan_detail(self, event=None):
        """Menampilkan detail film yang dipilih di panel kanan."""
        indeks = self.ambil_indeks_terpilih()

        if indeks is None:
            self.poster_img = None
            self.lbl_poster.config(image="", text="Pilih film\nuntuk melihat detail",
                                   font=(FONT, 10), fg=MUTED)
            self.lbl_d_judul.config(text="")
            self.lbl_d_info.config(text="")
            self.lbl_d_rating.config(text="")
            self.lbl_d_status.config(text="")
            self.lbl_d_sinopsis.config(text="")
            return

        film = self.daftar_film[indeks]
        gambar = self.muat_poster(film.poster)
        if gambar is not None:
            self.poster_img = gambar
            self.lbl_poster.config(image=gambar, text="")
        else:
            self.poster_img = None
            self.lbl_poster.config(image="", text=film.judul[0].upper(),
                                   font=(FONT, 72, "bold"), fg=ACCENT_HOVER)

        self.lbl_d_judul.config(text=film.judul)
        self.lbl_d_info.config(text="%s  |  %s  |  %d  |  %s" % (
            film.tipe, film.genre, film.tahun, format_durasi(film)))
        if film.rating > 0:
            self.lbl_d_rating.config(text="Rating: %d / 10" % film.rating)
        else:
            self.lbl_d_rating.config(text="Rating: belum dinilai")
        self.lbl_d_status.config(text="Status: " + film.status)
        self.lbl_d_sinopsis.config(text=film.sinopsis)

    # ------------------------------------------- TAMBAH / EDIT / HAPUS
    def tambah_film(self):
        self.buka_form(None)

    def edit_film(self):
        indeks = self.ambil_indeks_terpilih()
        if indeks is None:
            messagebox.showinfo("Edit Film", "Pilih film yang ingin diedit dulu.")
            return
        self.buka_form(indeks)

    def hapus_film(self):
        indeks = self.ambil_indeks_terpilih()
        if indeks is None:
            messagebox.showinfo("Hapus Film", "Pilih film yang ingin dihapus dulu.")
            return
        film = self.daftar_film[indeks]
        jawab = messagebox.askyesno("Hapus Film",
                                    "Yakin ingin menghapus '%s'?" % film.judul)
        if jawab:
            del self.daftar_film[indeks]
            simpan_data(self.daftar_film)
            self.refresh_semua()

    def refresh_semua(self):
        self.isi_tabel()
        self.isi_dashboard()

    def buat_baris_form(self, parent, label, baris):
        """Membuat label di kolom kiri form dan mengembalikannya."""
        lbl = tk.Label(parent, text=label, bg=PANEL, fg=MUTED, anchor="w",
                       font=(FONT, 10))
        lbl.grid(row=baris, column=0, sticky="nw", pady=6, padx=(0, 12))
        return lbl

    def buka_form(self, indeks):
        """Jendela form untuk tambah (indeks=None) atau edit film/serial."""
        jendela = tk.Toplevel(self.root)
        self.form_window = jendela
        if indeks is None:
            jendela.title("Tambah Film / Serial")
        else:
            jendela.title("Edit Film / Serial")
        jendela.configure(bg=PANEL, padx=24, pady=20)
        jendela.resizable(False, False)
        jendela.transient(self.root)
        jendela.grab_set()

        # nilai awal form
        if indeks is None:
            awal = Film("", GENRES[0], "", "", 0, STATUSES[0], "", "")
        else:
            awal = self.daftar_film[indeks]

        gaya_entry = {"bg": CARD, "fg": TEXT, "insertbackground": TEXT,
                      "relief": "flat", "font": (FONT, 10), "width": 34}

        self.buat_baris_form(jendela, "Judul", 0)
        e_judul = tk.Entry(jendela, **gaya_entry)
        e_judul.grid(row=0, column=1, ipady=4)
        e_judul.insert(0, awal.judul)

        self.buat_baris_form(jendela, "Tipe", 1)
        c_tipe = ttk.Combobox(jendela, values=TIPE, state="readonly", width=31)
        c_tipe.grid(row=1, column=1, sticky="w")
        c_tipe.set(awal.tipe)
        c_tipe.bind("<<ComboboxSelected>>", self.atur_tipe_form)

        self.buat_baris_form(jendela, "Genre", 2)
        c_genre = ttk.Combobox(jendela, values=GENRES, state="readonly", width=31)
        c_genre.grid(row=2, column=1, sticky="w")
        c_genre.set(awal.genre)

        self.buat_baris_form(jendela, "Tahun rilis", 3)
        e_tahun = tk.Entry(jendela, **gaya_entry)
        e_tahun.grid(row=3, column=1, ipady=4)
        e_tahun.insert(0, str(awal.tahun))

        # Durasi (untuk Film) dan Jumlah episode (untuk Serial) berada di baris
        # yang sama; salah satunya disembunyikan oleh atur_tipe_form().
        lbl_durasi = self.buat_baris_form(jendela, "Durasi (menit)", 4)
        e_durasi = tk.Entry(jendela, **gaya_entry)
        e_durasi.grid(row=4, column=1, ipady=4)
        if awal.durasi != 0:
            e_durasi.insert(0, str(awal.durasi))

        lbl_episode = self.buat_baris_form(jendela, "Jumlah episode", 4)
        e_episode = tk.Entry(jendela, **gaya_entry)
        e_episode.grid(row=4, column=1, ipady=4)
        if awal.episode != 0:
            e_episode.insert(0, str(awal.episode))

        self.buat_baris_form(jendela, "Status", 5)
        c_status = ttk.Combobox(jendela, values=STATUSES, state="readonly", width=31)
        c_status.grid(row=5, column=1, sticky="w")
        c_status.set(awal.status)

        self.buat_baris_form(jendela, "Rating (0-10)", 6)
        e_rating = tk.Entry(jendela, **gaya_entry)
        e_rating.grid(row=6, column=1, ipady=4)
        e_rating.insert(0, str(awal.rating))

        self.buat_baris_form(jendela, "Poster (opsional)", 7)
        baris_poster = tk.Frame(jendela, bg=PANEL)
        baris_poster.grid(row=7, column=1, sticky="w")
        e_poster = tk.Entry(baris_poster, bg=CARD, fg=TEXT,
                            insertbackground=TEXT, relief="flat",
                            font=(FONT, 10), width=25)
        e_poster.pack(side="left", ipady=4)
        e_poster.insert(0, awal.poster)
        self.buat_tombol(baris_poster, "Pilih...", self.pilih_poster,
                         "#3a3a3a").pack(side="left", padx=(6, 0))

        self.buat_baris_form(jendela, "Sinopsis", 8)
        t_sinopsis = tk.Text(jendela, width=34, height=5, bg=CARD, fg=TEXT,
                             insertbackground=TEXT, relief="flat",
                             font=(FONT, 10), wrap="word")
        t_sinopsis.grid(row=8, column=1)
        t_sinopsis.insert("1.0", awal.sinopsis)

        # simpan widget agar bisa dibaca di simpan_form()
        self.form = {"judul": e_judul, "tipe": c_tipe, "genre": c_genre,
                     "tahun": e_tahun, "durasi": e_durasi,
                     "episode": e_episode, "lbl_durasi": lbl_durasi,
                     "lbl_episode": lbl_episode, "status": c_status,
                     "rating": e_rating, "poster": e_poster,
                     "sinopsis": t_sinopsis}
        self.atur_tipe_form()

        tombol = tk.Frame(jendela, bg=PANEL)
        tombol.grid(row=9, column=0, columnspan=2, sticky="e", pady=(16, 0))
        self.buat_tombol(tombol, "Batal", jendela.destroy,
                         "#3a3a3a").pack(side="left", padx=6)
        self.buat_tombol(tombol, "Simpan",
                         lambda: self.simpan_form(indeks)).pack(side="left")

    def atur_tipe_form(self, event=None):
        """Tipe Film -> tampilkan Durasi. Tipe Serial -> tampilkan Jumlah episode."""
        if self.form["tipe"].get() == "Serial":
            self.form["lbl_durasi"].grid_remove()
            self.form["durasi"].grid_remove()
            self.form["lbl_episode"].grid()
            self.form["episode"].grid()
        else:
            self.form["lbl_episode"].grid_remove()
            self.form["episode"].grid_remove()
            self.form["lbl_durasi"].grid()
            self.form["durasi"].grid()

    def pilih_poster(self):
        """Membuka jendela pilih file, lalu mengisi kolom poster di form."""
        path = filedialog.askopenfilename(
            parent=self.form_window, title="Pilih poster film",
            filetypes=[("Gambar PNG / GIF", ("*.png", "*.gif"))])
        if path:
            self.form["poster"].delete(0, "end")
            self.form["poster"].insert(0, path)

    def simpan_form(self, indeks):
        """Membaca isi form, memvalidasi, lalu menyimpan."""
        judul = self.form["judul"].get().strip()
        tipe = self.form["tipe"].get()
        genre = self.form["genre"].get()
        tahun = self.form["tahun"].get().strip()
        durasi = self.form["durasi"].get().strip()
        episode = self.form["episode"].get().strip()
        status = self.form["status"].get()
        rating = self.form["rating"].get().strip()
        poster = self.form["poster"].get().strip()
        sinopsis = self.form["sinopsis"].get("1.0", "end").strip()

        pesan = validasi_film(judul, genre, tahun, durasi, rating, status,
                              self.daftar_film, indeks, poster, tipe, episode)
        if pesan != "":
            messagebox.showwarning("Input tidak valid", pesan,
                                   parent=self.form_window)
            return

        # poster yang dipilih dari luar folder disalin ke assets/posters
        try:
            poster = salin_poster(poster, judul)
        except OSError:
            messagebox.showwarning("Poster", "Poster gagal disalin. Coba file lain.",
                                   parent=self.form_window)
            return

        # Film menyimpan durasi (menit), Serial menyimpan jumlah episode
        if tipe == "Film":
            jumlah_menit = int(durasi)
            jumlah_episode = 0
        else:
            jumlah_menit = 0
            jumlah_episode = int(episode)

        film_baru = Film(judul, genre, int(tahun), jumlah_menit, int(rating),
                         status, sinopsis, poster, tipe, jumlah_episode)
        if indeks is None:
            self.daftar_film.append(film_baru)
        else:
            self.daftar_film[indeks] = film_baru

        simpan_data(self.daftar_film)
        self.form_window.destroy()
        self.refresh_semua()


# =====================================================================
# 5. PROGRAM UTAMA
# =====================================================================
def main():
    root = tk.Tk()
    WatchflixApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
