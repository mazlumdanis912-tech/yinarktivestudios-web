import os, io, math, random, subprocess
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

# 2. YINARKTIVEMUSIC RENK TEMALARI
TEMALAR = [
    {"bg_top": (4, 10, 24), "bg_bot": (8, 32, 64), "c1": (0, 210, 255), "c2": (120, 245, 255), "slogan": "F E E L   T H E   B E A T"},
    {"bg_top": (14, 6, 26), "bg_bot": (48, 12, 46), "c1": (255, 40, 150), "c2": (255, 140, 60), "slogan": "M U S I C   C O N N E C T S   U S"},
    {"bg_top": (12, 10, 6), "bg_bot": (36, 26, 10), "c1": (255, 195, 45), "c2": (255, 235, 140), "slogan": "P U R E   S O U N D"},
    {"bg_top": (10, 4, 22), "bg_bot": (34, 10, 58), "c1": (185, 55, 255), "c2": (240, 140, 255), "slogan": "E N E R G Y   N E V E R   S T O P S"},
]

# 3. GOOGLE DRIVE'DAN SIRADAKİ DOSYAYI İNDİRME
def drive_sarki_indir():
    q = (
        f"'{FOLDER_ID}' in parents and trashed=false and "
        "(mimeType contains 'audio/' or mimeType='video/mp4')"
    )
    res = drive.files().list(q=q, orderBy="createdTime asc", fields="files(id, name)").execute()
    files = res.get("files", [])
    if not files:
        print("Drive klasöründe işlenecek yeni dosya bulunamadı.")
        return None, None, None

    dosya = files[0]
    dosya_adi = dosya["name"]
    uzanti = os.path.splitext(dosya_adi)[1].lower() or ".mp3"
    yerel_yol = f"kaynak{uzanti}"

    request = drive.files().get_media(fileId=dosya["id"])
    fh = io.FileIO(yerel_yol, "wb")
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        _, done = downloader.next_chunk()

    temiz_isim = os.path.splitext(dosya_adi)[0]
    return dosya["id"], temiz_isim, yerel_yol

# 4. KEŞFET UYUMLU AÇIKLAMA VE POPÜLER HASHTAG OLUŞTURUCU
def aciklama_ve_etiket_olustur(isim, gorev):
    kelimeler = [k.strip().lower() for k in isim.replace("-", " ").split() if len(k.strip()) > 2]
    temel_etiketler = [
        isim, "YinarktiveMusic", "Yinarktive Music", "yeni müzik", "türkçe müzik",
        "new music", "music 2026", "music visualizer", "audio spectrum", "ncs",
        "bass boosted", "keşfet", "trend şarkılar"
    ] + kelimeler

    if gorev == "shorts":
        aciklama = (
            f"🎧 {isim} | YinarktiveMusic\n\n"
            f"🔥 En vurucu nakarat kesiti! Tam versiyonu kanalda yayında.\n"
            f"🔔 Yeni şarkıları kaçırmamak için abone olmayı ve bildirimleri açmayı unutma!\n"
            f"💬 Bu parça sana ne hissettirdi? Yorumlarda buluşalım!\n\n"
            f"#Shorts #YinarktiveMusic #Müzik #YeniMüzik #TürkçeMüzik #Keşfet #MusicVisualizer #Song #Viral #Trending"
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

# 6. ATMOSFERİK ARKA PLAN, SLOGAN VE SOL ALT MARKA LOGOSU
def arka_plan_hazirla(genislik, yukseklik, tema):
    y = np.linspace(0, 1, yukseklik)[:, None]
    x = np.linspace(-1, 1, genislik)[None, :]
    radyal = np.clip(1.0 - 0.55 * (x**2 + (y - 0.45)**2), 0.15, 1.0)
    bg = np.zeros((yukseklik, genislik, 3), dtype=np.float32)
    for ch in range(3):
        grad = tema["bg_top"][ch] * (1 - y) + tema["bg_bot"][ch] * y
        bg[:, :, ch] = grad * radyal

    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))
    draw = ImageDraw.Draw(img, "RGBA")

    ufuk_y = int(yukseklik * 0.76)
    c1 = tema["c1"]
    draw.line([(0, ufuk_y), (genislik, ufuk_y)], fill=(c1[0], c1[1], c1[2], 90), width=2)
    for i in range(-8, 9):
        x_ust = genislik // 2 + i * int(genislik * 0.04)
        x_alt = genislik // 2 + i * int(genislik * 0.14)
        draw.line([(x_ust, ufuk_y), (x_alt, yukseklik)], fill=(c1[0], c1[1], c1[2], 35), width=1)
    for j in range(1, 6):
        yy = ufuk_y + int((yukseklik - ufuk_y) * ((j / 5) ** 1.6))
        draw.line([(0, yy), (genislik, yy)], fill=(c1[0], c1[1], c1[2], 30), width=1)

    slogan_font = font_yukle(max(16, int(min(genislik, yukseklik) * 0.022)))
    slogan_y = int(yukseklik * 0.84) if yukseklik > genislik else int(yukseklik * 0.91)
    bbox = draw.textbbox((0, 0), tema["slogan"], font=slogan_font)
    tw = bbox[2] - bbox[0]
    draw.text(((genislik - tw) // 2, slogan_y), tema["slogan"], font=slogan_font, fill=(235, 240, 255, 190))

    if os.path.exists("logo.png"):
        logo = Image.open("logo.png").convert("RGBA")
        lw = int(genislik * 0.13)
        lh = int(logo.height * (lw / logo.width))
        logo = logo.resize((lw, lh), Image.LANCZOS)
        sol_x = int(genislik * 0.03)
        alt_y = yukseklik - lh - (int(yukseklik * 0.17) if yukseklik > genislik else int(yukseklik * 0.04))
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
def visualizer_video_olustur(ses_yolu, cikis_mp4, genislik=1280, yukseklik=720, baslangic=None, sure=None):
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
    bg_img = arka_plan_hazirla(genislik, yukseklik, tema)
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

# 9. EN COŞKULU 30 SANİYELİK NAKARATI BULMA
def en_iyi_nakarat_bul(ses_yolu):
    subprocess.run(["ffmpeg", "-y", "-i", ses_yolu, "-ac", "1", "-ar", "16000", "analiz.wav"], check=True)
    sr, data = wavfile.read("analiz.wav")
    data = data.astype(np.float32)
    pencere = sr * 30
    if len(data) <= pencere:
        return 0
    enerji = np.convolve(data**2, np.ones(pencere), mode="valid")
    return int(np.argmax(enerji) / sr)

# 10. YOUTUBE'A YÜKLEME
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
    req.execute()

# ANA ÇALIŞMA AKIŞI
fid, isim, yerel_dosya = drive_sarki_indir()
if fid:
    uzanti = os.path.splitext(yerel_dosya)[1].lower()

    # DURUM A: DOĞRUDAN MP4 VİDEO DOSYASI İSE OLDUĞU GİBİ PAYLAŞ
    if uzanti == ".mp4":
        if GOREV == "uzun":
            aciklama, etiketler = aciklama_ve_etiket_olustur(isim, "uzun")
            youtube_yukle(yerel_dosya, f"{isim} | YinarktiveMusic", aciklama, etiketler)
            drive.files().delete(fileId=fid).execute()
            print(f"Hazır MP4 video olduğu gibi yayınlandı ve Drive'dan silindi: {isim}")
        elif GOREV == "shorts":
            aciklama, etiketler = aciklama_ve_etiket_olustur(isim, "shorts")
            youtube_yukle(yerel_dosya, f"{isim} #Shorts", aciklama, etiketler)
            print(f"Hazır MP4 video Shorts olarak olduğu gibi yayınlandı: {isim}")

    # DURUM B: SES DOSYASI (MP3, WAV VB.) İSE VISUALIZER + LOGO ÜRET VE PAYLAŞ
    else:
        if GOREV == "uzun":
            aciklama, etiketler = aciklama_ve_etiket_olustur(isim, "uzun")
            visualizer_video_olustur(yerel_dosya, "tam_video.mp4", genislik=1280, yukseklik=720)
            youtube_yukle("tam_video.mp4", f"{isim} | YinarktiveMusic", aciklama, etiketler)
            drive.files().delete(fileId=fid).execute()
            print(f"Ses dosyasından tam video üretildi ve Drive'dan silindi: {isim}")
        elif GOREV == "shorts":
            aciklama, etiketler = aciklama_ve_etiket_olustur(isim, "shorts")
            baslangic = en_iyi_nakarat_bul(yerel_dosya)
            visualizer_video_olustur(yerel_dosya, "shorts_video.mp4", genislik=720, yukseklik=1280, baslangic=baslangic, sure=30)
            youtube_yukle("shorts_video.mp4", f"{isim} #Shorts", aciklama, etiketler)
            print(f"Ses dosyasından nakarat Shorts üretildi: {isim}")
    
