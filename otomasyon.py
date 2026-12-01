import os, io, subprocess
import numpy as np
from scipy.io import wavfile
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload, MediaFileUpload

creds = Credentials(
    None,
    refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YOUTUBE_CLIENT_ID"],
    client_secret=os.environ["YOUTUBE_CLIENT_SECRET"]
)

drive = build("drive", "v3", credentials=creds)
youtube = build("youtube", "v3", credentials=creds)

GOREV = os.environ.get("GOREV_TIPI", "uzun")
FOLDER_ID = os.environ["DRIVE_FOLDER_ID"]

def drive_video_indir():
    q = f"'{FOLDER_ID}' in parents and mimeType='video/mp4' and trashed=false"
    res = drive.files().list(q=q, fields="files(id, name)").execute()
    files = res.get("files", [])
    if not files:
        return None, None
    dosya = files[0]
    request = drive.files().get_media(fileId=dosya["id"])
    fh = io.FileIO("kaynak.mp4", "wb")
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        _, done = downloader.next_chunk()
    return dosya["id"], dosya["name"].replace(".mp4", "")

def en_iyi_nakarat_kes(giris_mp4, cikis_mp4):
    subprocess.run(["ffmpeg", "-y", "-i", giris_mp4, "-ac", "1", "-ar", "16000", "ses.wav"], check=True)
    sr, data = wavfile.read("ses.wav")
    data = data.astype(np.float32)
    pencere = sr * 30
    if len(data) <= pencere:
        baslangic = 0
    else:
        enerji = np.convolve(data**2, np.ones(pencere), mode="valid")
        baslangic = int(np.argmax(enerji) / sr)
    subprocess.run([
        "ffmpeg", "-y", "-ss", str(baslangic), "-t", "30", "-i", giris_mp4,
        "-vf", "crop=ih*(9/16):ih,scale=1080:1920", "-c:v", "libx264", "-c:a", "aac", cikis_mp4
    ], check=True)

def youtube_yukle(dosya_yolu, baslik, aciklama, etiketler):
    body = {
        "snippet": {"title": baslik[:100], "description": aciklama, "tags": etiketler, "categoryId": "10"},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    }
    media = MediaFileUpload(dosya_yolu, chunksize=-1, resumable=True)
    req = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    req.execute()

fid, isim = drive_video_indir()
if fid:
    if GOREV == "uzun":
        youtube_yukle("kaynak.mp4", isim, f"{isim}\n#music #newmusic", ["music", "newmusic"])
        drive.files().delete(fileId=fid).execute()
    elif GOREV == "shorts":
        en_iyi_nakarat_kes("kaynak.mp4", "shorts.mp4")
        youtube_yukle("shorts.mp4", f"{isim} #Shorts", f"{isim} #Shorts #music", ["Shorts", "music"])
