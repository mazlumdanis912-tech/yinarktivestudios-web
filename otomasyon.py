import os, io, subprocess
import numpy as np
from scipy.io import wavfile
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload, MediaFileUpload

creds = Credentials(
    None,
    refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"].strip(),
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YOUTUBE_CLIENT_ID"].strip(),
    client_secret=os.environ["YOUTUBE_CLIENT_SECRET"].strip()
)

drive = build("drive", "v3", credentials=creds)
youtube = build("youtube", "v3", credentials=creds)

GOREV = os.environ.get("GOREV_TIPI", "uzun")
FOLDER_ID = os.environ["DRIVE_FOLDER_ID"].strip()

def drive_sarki_indir():
    q = (
        f"'{FOLDER_ID}' in parents and trashed=false and "
        "(mimeType contains 'audio/' or mimeType='video/mp4')"
    )
    res = drive.files().list(q=q, orderBy="createdTime asc", fields="files(id, name)").execute()
    files = res.get("files", [])
    if not files:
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

def ncs_video_olustur(ses_yolu, cikis_mp4, genislik=1920, yukseklik=1080, baslangic=None, sure=None):
    dalga_h = int(yukseklik * 0.42)
    filtre = (
        f"[0:a]showwaves=s={genislik}x{dalga_h}:mode=cline:rate=30:colors=0x00f2fe|0xff007f,format=rgba[w];"
        f"[w]split[w1][w2];"
        f"[w1]gblur=sigma=20[glow];"
        f"color=c=0x070a12:s={genislik}x{yukseklik}:r=30[bg];"
        f"[bg][glow]overlay=(W-w)/2:(H-h)/2:shortest=1[bg2];"
        f"[bg2][w2]overlay=(W-w)/2:(H-h)/2:shortest=1,format=yuv420p[v]"
    )
    komut = ["ffmpeg", "-y"]
    if baslangic is not None and sure is not None:
        komut += ["-ss", str(baslangic), "-t", str(sure)]
    komut += [
        "-i", ses_yolu,
        "-filter_complex", filtre,
        "-map", "[v]", "-map", "0:a",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", cikis_mp4
    ]
    subprocess.run(komut, check=True)

def en_iyi_nakarat_bul(ses_yolu):
    subprocess.run(["ffmpeg", "-y", "-i", ses_yolu, "-ac", "1", "-ar", "16000", "analiz.wav"], check=True)
    sr, data = wavfile.read("analiz.wav")
    data = data.astype(np.float32)
    pencere = sr * 30
    if len(data) <= pencere:
        return 0
    enerji = np.convolve(data**2, np.ones(pencere), mode="valid")
    return int(np.argmax(enerji) / sr)

def youtube_yukle(dosya_yolu, baslik, aciklama, etiketler):
    body = {
        "snippet": {"title": baslik[:100], "description": aciklama, "tags": etiketler, "categoryId": "10"},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    }
    media = MediaFileUpload(dosya_yolu, chunksize=-1, resumable=True)
    req = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    req.execute()

fid, isim, yerel_dosya = drive_sarki_indir()
if fid:
    if GOREV == "uzun":
        ncs_video_olustur(yerel_dosya, "tam_video.mp4", genislik=1920, yukseklik=1080)
        youtube_yukle("tam_video.mp4", isim, f"{isim}\n#music #newmusic #visualizer", ["music", "newmusic", "visualizer"])
        drive.files().delete(fileId=fid).execute()
    elif GOREV == "shorts":
        baslangic = en_iyi_nakarat_bul(yerel_dosya)
        ncs_video_olustur(yerel_dosya, "shorts_video.mp4", genislik=1080, yukseklik=1920, baslangic=baslangic, sure=30)
        youtube_yukle("shorts_video.mp4", f"{isim} #Shorts", f"{isim} #Shorts #music", ["Shorts", "music"])
