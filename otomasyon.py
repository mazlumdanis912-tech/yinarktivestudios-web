import os, io, json, math, random, subprocess
import numpy as np
from scipy.io import wavfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload, MediaFileUpload

# 1. GOOGLE API BAĞLANTISI
creds = Credentials(
    None,
    refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"].strip(),
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YOUTUBE_CLIENT_ID"].strip(),
    client_secret=os.environ["YOUTUBE_CLIENT_SECRET"].strip()
)

drive = build("drive", "v3", credentials=creds)
youtube = build("youtube", "v3", credentials=creds)

GOREV = os.environ.get("GOREV_TIPI", "uzun").strip()
FOLDER_ID = os.environ["DRIVE_FOLDER_ID"].strip()
DURUM_DOSYASI = "durum.json"

# 2. YINARKTIVEMUSIC RENK TEMALARI (Kapak yoksa veya çerçeve/bar rengi için)
TEMALAR = [
    {"bg_top": (4, 10, 24), "bg_bot": (8, 32, 64), "c1": (0, 210, 255), "c2": (120, 245, 255), "slogan": "F E E L   T H E   B E A T"},
    {"bg_top": (14, 6, 26), "bg_bot": (48, 12, 46), "c1": (255, 40, 150), "c2": (255, 140, 60), "slogan": "M U S I C   C O N N E C T S   U S"},
    {"bg_top": (12, 10, 6), "bg_bot": (36, 26, 10), "c1": (255, 195, 45), "c2": (255, 235, 140), "slogan": "P U R E   S O U N D"},
    {"bg_top": (10, 4, 22), "bg_bot": (34, 10, 58), "c1": (185, 55, 255), "c2": (240, 140, 255), "slogan": "E N E R G Y   N E V E R   S T O P S"},
]

# DURUM YÖNETİMİ
def durum_yukle():
    if os.path.exists(DURUM_DOSYASI):
        with open(DURUM_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "paylasilan_idleri": [],
        "aktif_dosya_id": "",
        "aktif_kapak_id": "",
        "aktif_isim": "",
        "aktif_uzanti": "",
        "son_uzun_video_id": "",
        "kullanilan_kesitler": []
    }

def durum_kaydet(durum):
    with open(DURUM_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(durum, f, ensure_ascii=False, indent=2)

# 3. GOOGLE DRIVE İŞLEMLERİ
def dosya_indir(file_id, hedef_yol):
    request = drive.files().get_media(fileId=file_id)
    with io.FileIO(hedef_yol, "wb") as fh:
        downloader = MediaIoBaseDownload(fh, request)
        done = False
        while not done:
            _, done = downloader.next_chunk()

def drive_siradaki_sarkiyi_bul(durum):
    q = f"'{FOLDER_ID}' in parents and trashed=false"
    res = drive.files().list(q=q, orderBy="createdTime asc", fields="files(id, name, mimeType)").execute()
    files = res.get("files", [])

    medyalar = []
    kapaklar = {}

    for f in files:
        ad, ext = os.path.splitext(f["name"])
        ext_low = ext.lower()
        if ext_low in [".mp3", ".wav", ".m4a", ".flac", ".mp4"]:
            medyalar.append(f)
        elif ext_low in [".png", ".jpg", ".jpeg", ".webp"]:
            kapaklar[ad.strip().lower()] = f["id"]

    for f in medyalar:
        if f["id"] not in durum["paylasilan_idleri"]:
            temiz_isim = os.path.splitext(f["name"])[0]
            kapak_id = kapaklar.get(temiz_isim.strip().lower(), "")
            return f, temiz_isim, kapak_id

    return None, None, None

# 4. KEŞFET UYUMLU AÇIKLAMA VE POPÜLER HASHTAG OLUŞTURUCU
def aciklama_ve_etiket_olustur(isim, gorev, uzun_video_id=""):
    kelimeler = [k.strip().lower() for k in isim.replace("-", " ").split() if len(k.strip()) > 2]
    temel_etiketler = [
        isim, "YinarktiveMusic", "Yinarktive Music", "yeni müzik", "türkçe müzik",
        "new music", "music 2026", "music visualizer", "audio spectrum", "ncs",
        "bass boosted", "keşfet", "trend şarkılar"
    ] + kelimeler

    if gorev == "shorts":
        link_satiri = f"🎵 Şarkının Tamamı: https://youtu.be/{uzun_video_id}\n\n" if uzun_video_id else ""
        aciklama = (
            f"🎧 {isim} | YinarktiveMusic\n\n"
            f"{link_satiri}"
            f"🔥 En sevilen kısmı! Tam versiyonu kanalda yayında.\n"
            f"🔔 Yeni şarkıları kaçırmamak için abone olmayı ve bildirimleri açmayı unutma!\n"
            f"💬 Bu parça sana ne hissettirdi? Yorumlarda buluşalım!\n\n"
            f"#Shorts #Türkçepop #TurkishSong #YeniMüzik #TürkçeMüzik #Keşfet #TrendSong #Song #Viral #Trending"
        )
        return aciklama, ["Shorts", "YouTube Shorts"] + temel_etiketler

    aciklama = (
        f"🎵 {isim} | YinarktiveMusic (Official Audio Visualizer)\n\n"
        f"🎧 En iyi deneyim için kulaklığını tak ve ritme bırak.\n"
        f"🔔 Yeni şarkılardan ilk senin haberin olsun: Abone olup bildirimleri açmayı unutma!\n"
        f"❤️ Beğenerek ve çalma listene ekleyerek destek olabilirsin.\n\n"
        f"#YinarktiveMusic #YeniMüzik #Müzik #TürkçeMüzik #MusicVisualizer #AudioSpectrum #NCS #Music2026 #Keşfet #ChillMusic"
    )
    return aciklama, temel_etiketler

# 5. YAZI TİPİ YÜKLEYİCİ
def font_yukle(boyut):
    for yol in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]:
        if os.path.exists(yol):
            return ImageFont.truetype(yol, boyut)
    return ImageFont.load_default()

def cok_satirli_baslik_ciz(draw, metin, x, y, max_genislik, max_boyut, hiza="left"):
    satirlar = []
    kelimeler = metin.upper().split()
    if len(kelimeler) >= 3:
        orta = math.ceil(len(kelimeler) / 2)
        satirlar = [" ".join(kelimeler[:orta]), " ".join(kelimeler[orta:])]
    else:
        satirlar = [" ".join(kelimeler)]

    boyut = max_boyut
    font = font_yukle(boyut)
    while boyut > 22:
        en_genis = max(draw.textbbox((0, 0), s, font=font)[2] for s in satirlar)
        if en_genis <= max_genislik:
            break
        boyut -= 2
        font = font_yukle(boyut)

    satir_yukseklik = int(boyut * 1.18)
    toplam_h = satir_yukseklik * len(satirlar)
    bas_y = y - toplam_h // 2

    for idx, s in enumerate(satirlar):
        bbox = draw.textbbox((0, 0), s, font=font)
        tw = bbox[2] - bbox[0]
        tx = x if hiza == "left" else x - tw // 2
        ty = bas_y + idx * satir_yukseklik
        # Okunabilirlik için gölge
        draw.text((tx + 3, ty + 3), s, font=font, fill=(0, 0, 0, 210))
        draw.text((tx, ty), s, font=font, fill=(255, 255, 255, 248))

# 6. HİBRİT ARKA PLAN (KAPAK GÖRSELİ VARSA KULLAN, YOKSA ATMOSFERİK IZGARA ÜRET)
def arka_plan_hazirla(genislik, yukseklik, tema, kapak_yolu=None, sarki_ismi=""):
    c1 = tema["c1"]
    dikey = yukseklik > genislik

    if kapak_yolu and os.path.exists(kapak_yolu):
        kapak = Image.open(kapak_yolu).convert("RGB")
        # En-boy oranını bozmadan ekranı dolduracak şekilde kırp (Center Crop)
        oran_hedef = genislik / yukseklik
        oran_kapak = kapak.width / kapak.height
        if oran_kapak > oran_hedef:
            yeni_w = int(kapak.height * oran_hedef)
            sol = (kapak.width - yeni_w) // 2
            kapak = kapak.crop((sol, 0, sol + yeni_w, kapak.height))
        else:
            yeni_h = int(kapak.width / oran_hedef)
            ust = (kapak.height - yeni_h) // 2
            kapak = kapak.crop((0, ust, kapak.width, ust + yeni_h))

        img = kapak.resize((genislik, yukseklik), Image.LANCZOS)
        if dikey:
            img = img.filter(ImageFilter.GaussianBlur(radius=6))

        # Visualizer ve yazıların net parlaması için koyu sinematik filtre
        karartma = Image.new("RGBA", (genislik, yukseklik), (6, 6, 16, 105))
        img = Image.alpha_composite(img.convert("RGBA"), karartma).convert("RGB")
    else:
        y = np.linspace(0, 1, yukseklik)[:, None]
        x = np.linspace(-1, 1, genislik)[None, :]
        radyal = np.clip(1.0 - 0.55 * (x**2 + (y - 0.45)**2), 0.15, 1.0)
        bg = np.zeros((yukseklik, genislik, 3), dtype=np.float32)
        for ch in range(3):
            grad = tema["bg_top"][ch] * (1 - y) + tema["bg_bot"][ch] * y
            bg[:, :, ch] = grad * radyal
        img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))

    draw = ImageDraw.Draw(img, "RGBA")

    # Alt perspektif çizgisi ve slogan
    ufuk_y = int(yukseklik * 0.78) if not dikey else int(yukseklik * 0.80)
    draw.line([(int(genislik * 0.15), ufuk_y), (int(genislik * 0.85), ufuk_y)], fill=(c1[0], c1[1], c1[2], 120), width=2)

    slogan_font = font_yukle(max(15, int(min(genislik, yukseklik) * 0.020)))
    slogan_y = int(yukseklik * 0.84) if dikey else int(yukseklik * 0.91)
    bbox = draw.textbbox((0, 0), tema["slogan"], font=slogan_font)
    tw = bbox[2] - bbox[0]
    draw.text(((genislik - tw) // 2 + 2, slogan_y + 2), tema["slogan"], font=slogan_font, fill=(0, 0, 0, 200))
    draw.text(((genislik - tw) // 2, slogan_y), tema["slogan"], font=slogan_font, fill=(240, 245, 255, 215))

    # Şarkı İsmi Yerleşimi (Örnek görseldeki gibi sol tarafta veya Shorts'ta üstte)
    if sarki_ismi:
        if not dikey:
            cok_satirli_baslik_ciz(
                draw, sarki_ismi,
                x=int(genislik * 0.045),
                y=int(yukseklik * 0.46),
                max_genislik=int(genislik * 0.25),
                max_boyut=int(yukseklik * 0.068),
                hiza="left"
            )
        else:
            cok_satirli_baslik_ciz(
                draw, sarki_ismi,
                x=genislik // 2,
                y=int(yukseklik * 0.15),
                max_genislik=int(genislik * 0.84),
                max_boyut=int(genislik * 0.072),
                hiza="center"
            )

    # Sol Alt Marka Logosu (logo.png)
    if os.path.exists("logo.png"):
        logo = Image.open("logo.png").convert("RGBA")
        lw = int(genislik * 0.13)
        lh = int(logo.height * (lw / logo.width))
        logo = logo.resize((lw, lh), Image.LANCZOS)
        sol_x = int(genislik * 0.03)
        alt_y = yukseklik - lh - (int(yukseklik * 0.17) if dikey else int(yukseklik * 0.04))
        img.paste(logo, (sol_x, alt_y), logo)

    return img

# 7. MERKEZDEKİ "Y" AMBLEMİ VE YINARKTIVE MUSIC YAZISI
def merkez_amblem_ciz(draw, cx, cy, yaricap):
    draw.ellipse(
        [cx - yaricap, cy - yaricap, cx + yaricap, cy + yaricap],
        fill=(6, 8, 16, 238)
    )
    s = yaricap * 0.34
    oy = -yaricap * 0.16
    kalinlik = max(3, int(yaricap * 0.035))
    beyaz = (255, 255, 255, 250)

    draw.line([(cx - s * 0.85, cy + oy - s * 0.85), (cx - s * 0.12, cy + oy + s * 0.05), (cx - s * 0.12, cy + oy + s * 0.95)], fill=beyaz, width=kalinlik)
    draw.line([(cx + s * 0.85, cy + oy - s * 0.85), (cx + s * 0.12, cy + oy + s * 0.05), (cx + s * 0.12, cy + oy + s * 0.95)], fill=beyaz, width=kalinlik)
    draw.line([(cx - s * 0.45, cy + oy - s * 0.85), (cx, cy + oy - s * 0.25), (cx + s * 0.45, cy + oy - s * 0.85)], fill=beyaz, width=kalinlik)

    f_ana = font_yukle(max(14, int(yaricap * 0.165)))
    f_alt = font_yukle(max(10, int(yaricap * 0.095)))

    t1 = "YINARKTIVE"
    b1 = draw.textbbox((0, 0), t1, font=f_ana)
    draw.text((cx - (b1[2] - b1[0]) // 2, cy + yaricap * 0.26), t1, font=f_ana, fill=(255, 255, 255, 250))

    t2 = "M U S I C"
    b2 = draw.textbbox((0, 0), t2, font=f_alt)
    draw.text((cx - (b2[2] - b2[0]) // 2, cy + yaricap * 0.48), t2, font=f_alt, fill=(210, 225, 245, 220))

# 8. RİTME DUYARLI DAİRESEL MUSIC VISUALIZER ÜRETİCİ
def visualizer_video_olustur(ses_yolu, cikis_mp4, genislik=1280, yukseklik=720, baslangic=None, sure=None, kapak_yolu=None, sarki_ismi=""):
    fps = 30
    temp_wav = "render_ses.wav"
    kesim_cmd = ["ffmpeg", "-y"]
    if baslangic is not None and sure is not None:
        kesim_cmd += ["-ss", str(baslangic), "-t", str(sure)]
    kesim_cmd += ["-i", ses_yolu, "-ac", "1", "-ar", "22050", temp_wav]
    subprocess.run(kesim_cmd, check=True)

    sr, data = wavfile.read(temp_wav)
    data = data.astype(np.float32) / 32768.0
    toplam_kare = int(len(data) / sr * fps)
    ornek_per_kare = int(sr / fps)

    tema = random.choice(TEMALAR)
    bg_img = arka_plan_hazirla(genislik, yukseklik, tema, kapak_yolu=kapak_yolu, sarki_ismi=sarki_ismi)
    cx, cy = genislik // 2, int(yukseklik * 0.46)
    temel_r = int(min(genislik, yukseklik) * 0.21)
    max_bar = int(min(genislik, yukseklik) * 0.16)
    cubuk_sayisi = 96
    acilar = np.linspace(-math.pi / 2, 3 * math.pi / 2, cubuk_sayisi, endpoint=False)
    cos_a = np.cos(acilar)
    sin_a = np.sin(acilar)

    rng = np.random.default_rng(42)
    p_x = rng.uniform(0, genislik, 55)
    p_y = rng.uniform(0, yukseklik, 55)
    p_v = rng.uniform(0.6, 2.2, 55)
    p_r = rng.integers(1, 4, 55)

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{genislik}x{yukseklik}", "-pix_fmt", "rgb24", "-r", str(fps),
        "-i", "-",
        "-i", temp_wav,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", cikis_mp4
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    onceki_barlar = np.zeros(cubuk_sayisi)
    c1, c2 = tema["c1"], tema["c2"]

    for f in range(toplam_kare):
        bas = f * ornek_per_kare
        parca = data[bas:bas + 2048]
        if len(parca) < 2048:
            parca = np.pad(parca, (0, 2048 - len(parca)))

        fft = np.abs(np.fft.rfft(parca * np.hanning(len(parca))))
        yari = cubuk_sayisi // 2
        bantlar = np.array_split(fft[2:260], yari)
        degerler = np.array([np.mean(b) for b in bantlar])
        degerler = np.log1p(degerler * 18.0) / 4.2
        degerler = np.clip(degerler, 0.04, 1.0)
        simetrik = np.concatenate([degerler, degerler[::-1]])

        barlar = np.maximum(simetrik, onceki_barlar * 0.78)
        onceki_barlar = barlar

        bas_enerji = float(np.mean(degerler[:6]))
        r = int(temel_r * (1.0 + 0.14 * bas_enerji))

        glow_katman = Image.new("RGBA", (genislik, yukseklik), (0, 0, 0, 0))
        gdraw = ImageDraw.Draw(glow_katman)

        p_y = (p_y - p_v * (1.0 + bas_enerji * 2.5)) % yukseklik
        for px, py, pr in zip(p_x, p_y, p_r):
            gdraw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(c2[0], c2[1], c2[2], 140))

        kalinlik = max(3, int(min(genislik, yukseklik) * 0.0055))
        gdraw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(c1[0], c1[1], c1[2], 255), width=kalinlik + 3)

        for i in range(cubuk_sayisi):
            uzunluk = int(barlar[i] * max_bar)
            x1 = cx + (r + 2) * cos_a[i]
            y1 = cy + (r + 2) * sin_a[i]
            x2 = cx + (r + 2 + uzunluk) * cos_a[i]
            y2 = cy + (r + 2 + uzunluk) * sin_a[i]
            oran = barlar[i]
            renk = (
                int(c1[0] * (1 - oran) + c2[0] * oran),
                int(c1[1] * (1 - oran) + c2[1] * oran),
                int(c1[2] * (1 - oran) + c2[2] * oran),
                255
            )
            gdraw.line([(x1, y1), (x2, y2)], fill=renk, width=kalinlik)

        halo = glow_katman.filter(ImageFilter.GaussianBlur(radius=9))
        kare = bg_img.convert("RGBA")
        kare = Image.alpha_composite(kare, halo)
        kare = Image.alpha_composite(kare, glow_katman)

        cdraw = ImageDraw.Draw(kare)
        merkez_amblem_ciz(cdraw, cx, cy, r - 3)
        cdraw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, 230), width=max(2, kalinlik // 2))

        proc.stdin.write(kare.convert("RGB").tobytes())

    proc.stdin.close()
    proc.wait()

# 9. TEKRARSIZ EN COŞKULU 30 SANİYELİK NAKARAT KESİTLERİNİ BULMA
def tekrarsiz_nakarat_sec(ses_yolu, kullanilan_kesitler, sure=30):
    subprocess.run(["ffmpeg", "-y", "-i", ses_yolu, "-ac", "1", "-ar", "16000", "analiz.wav"], check=True)
    sr, data = wavfile.read("analiz.wav")
    data = data.astype(np.float32)
    toplam_sn = int(len(data) / sr)
    if toplam_sn <= sure + 5:
        return 0, []

    adaylar = []
    # İlk 8 saniye introyu atlayıp 10'ar saniyelik adımlarla enerji ölç
    for bas in range(8, toplam_sn - sure, 10):
        parca = data[bas * sr : (bas + sure) * sr]
        enerji = float(np.mean(parca ** 2))
        adaylar.append((enerji, bas))

    adaylar.sort(reverse=True, key=lambda x: x[0])

    # Birbirine 25 saniyeden yakın olmayan en enerjik bölgeleri listele
    farkli_bolgeler = []
    for _, sn in adaylar:
        if all(abs(sn - mevcut) >= 25 for mevcut in farkli_bolgeler):
            farkli_bolgeler.append(sn)

    # Daha önce kullanılmamış en yüksek enerjili kesiti seç
    for sn in farkli_bolgeler:
        if all(abs(sn - kul) >= 20 for kul in kullanilan_kesitler):
            return sn, kullanilan_kesitler + [sn]

    # Tüm nakaratlar kullanıldıysa sıfırla ve en güçlüsünden yeniden başla
    ilk = farkli_bolgeler[0] if farkli_bolgeler else 10
    return ilk, [ilk]

# 10. YOUTUBE'A YÜKLEME (Yüklenen Video ID'sini döndürür)
def youtube_yukle(dosya_yolu, baslik, aciklama, etiketler):
    body = {
        "snippet": {
            "title": baslik[:100],
            "description": aciklama,
            "tags": etiketler[:30],
            "categoryId": "10"
        },
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    }
    media = MediaFileUpload(dosya_yolu, chunksize=-1, resumable=True)
    req = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    resp = req.execute()
    return resp["id"]

# ANA ÇALIŞMA AKIŞI
durum = durum_yukle()

if GOREV == "uzun":
    dosya, isim, kapak_id = drive_siradaki_sarkiyi_bul(durum)
    if not dosya:
        print("Drive klasöründe henüz paylaşılmamış yeni şarkı bulunamadı.")
    else:
        uzanti = os.path.splitext(dosya["name"])[1].lower() or ".mp3"
        yerel_dosya = f"kaynak{uzanti}"
        dosya_indir(dosya["id"], yerel_dosya)

        kapak_yolu = None
        if kapak_id:
            kapak_yolu = "kapak.png"
            dosya_indir(kapak_id, kapak_yolu)

        aciklama, etiketler = aciklama_ve_etiket_olustur(isim, "uzun")

        if uzanti == ".mp4":
            vid_id = youtube_yukle(yerel_dosya, f"{isim} | YinarktiveMusic", aciklama, etiketler)
        else:
            visualizer_video_olustur(
                yerel_dosya, "tam_video.mp4",
                genislik=1280, yukseklik=720,
                kapak_yolu=kapak_yolu, sarki_ismi=isim
            )
            vid_id = youtube_yukle("tam_video.mp4", f"{isim} | YinarktiveMusic", aciklama, etiketler)

        # Yeni paylaşılan videoyu aktif kaynak yap ve Shorts kesit sayacını sıfırla
        durum["paylasilan_idleri"].append(dosya["id"])
        durum["aktif_dosya_id"] = dosya["id"]
        durum["aktif_kapak_id"] = kapak_id
        durum["aktif_isim"] = isim
        durum["aktif_uzanti"] = uzanti
        durum["son_uzun_video_id"] = vid_id
        durum["kullanilan_kesitler"] = []
        durum_kaydet(durum)
        print(f"Uzun video yayınlandı ({vid_id}) ve aktif kaynak olarak kaydedildi: {isim}")

elif GOREV == "shorts":
    if not durum.get("aktif_dosya_id"):
        print("Henüz yayınlanmış aktif bir uzun video bulunmuyor. Önce 'uzun' görevi çalıştırılmalı.")
    else:
        isim = durum["aktif_isim"]
        uzanti = durum.get("aktif_uzanti", ".mp3")
        yerel_dosya = f"kaynak{uzanti}"
        dosya_indir(durum["aktif_dosya_id"], yerel_dosya)

        kapak_yolu = None
        if durum.get("aktif_kapak_id"):
            kapak_yolu = "kapak.png"
            dosya_indir(durum["aktif_kapak_id"], kapak_yolu)

        baslangic, guncel_kesitler = tekrarsiz_nakarat_sec(
            yerel_dosya,
            durum.get("kullanilan_kesitler", []),
            sure=30
        )

        aciklama, etiketler = aciklama_ve_etiket_olustur(
            isim, "shorts", uzun_video_id=durum.get("son_uzun_video_id", "")
        )

        if uzanti == ".mp4":
            subprocess.run(
                ["ffmpeg", "-y", "-ss", str(baslangic), "-t", "30", "-i", yerel_dosya, "-c", "copy", "shorts_video.mp4"],
                check=True
            )
        else:
            visualizer_video_olustur(
                yerel_dosya, "shorts_video.mp4",
                genislik=720, yukseklik=1280,
                baslangic=baslangic, sure=30,
                kapak_yolu=kapak_yolu, sarki_ismi=isim
            )

        shorts_id = youtube_yukle("shorts_video.mp4", f"{isim} #Shorts", aciklama, etiketler)
        durum["kullanilan_kesitler"] = guncel_kesitler
        durum_kaydet(durum)
        print(f"Tekrarsız Shorts yayınlandı ({baslangic}. saniyeden itibaren - {shorts_id}): {isim}")
