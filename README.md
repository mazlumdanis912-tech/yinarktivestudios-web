# YİNARKTİVE STUDİOS - Resmi Web Sitesi
**Domain:** `yinarktivestudios.com.tr`  
**E-posta:** `yinarktivestudios@gmail.com`  
**İlk Proje:** MLBB Hub (Google Play Kapalı Test)

---

## 📁 Proje Dosya Yapısı

```text
Yinarktive Studios Web/
├── index.html               # Ana web sitesi (Tüm bölümler, SEO meta, Schema.org)
├── styles.css               # Modern karanlık tema, tipografi, animasyonlar ve responsive tasarım
├── app.js                   # Mobil menü, rehber filtreleme, tam metin okuma modalı, iletişim formu
├── sitemap.xml              # Google arama motoru site haritası
├── robots.txt               # Arama motoru tarama kuralları
├── .htaccess                # Turkticaret.net / Apache için HTTPS & WWW yönlendirme, sıkıştırma ve önbellek
├── _redirects               # Cloudflare Pages / Netlify yönlendirme kuralları
├── vercel.json              # Vercel barındırma ve header yapılandırması
└── assets/
    ├── favicon.svg          # Stüdyo logosu & tarayıcı sekme ikonu
    ├── og-image.svg         # Sosyal medya ve mesajlaşma (WhatsApp, Twitter vb.) paylaşım önizleme kartı
    └── mlbbhub-showcase.svg # MLBB Hub profesyonel mockup vitrin görseli
```

---

## 🚀 1. Yerelde Nasıl Görüntülenir ve Test Edilir?

### Yöntem A: Doğrudan Tarayıcıda Açma (En Hızlı)
`index.html` dosyasına çift tıklayarak Chrome, Edge veya dilediğiniz herhangi bir tarayıcıda doğrudan açabilirsiniz.

### Yöntem B: Yerel HTTP Sunucusu ile Açma (Tavsiye Edilen)
Terminal veya PowerShell üzerinden:
```bash
# Node.js ile hızlı test:
npx serve "C:\Users\DMC BİLGİSAYAR\Desktop\Yinarktive Studios Web"

# Veya Python ile:
cd "C:\Users\DMC BİLGİSAYAR\Desktop\Yinarktive Studios Web"
python -m http.server 8000
```
Ardından tarayıcınızdan `http://localhost:8000` (veya `http://localhost:3000`) adresine gidebilirsiniz.

---

## 🌐 2. Turkticaret.net Üzerinden Domain (`yinarktivestudios.com.tr`) Bağlama Adımları

Web sitenizi yayınlamak için iki harika seçeneğiniz vardır:

### Seçenek 1: Turkticaret.net Hosting (cPanel / Plesk) Kullanıyorsanız

1. **Turkticaret.net Hesabınıza Giriş Yapın:**
   - [Turkticaret.net](https://www.turkticaret.net) adresinden üye girişi yapın.
   - **Müşteri Paneli** > **Hosting Yönetimi** bölümünden hosting paketinizin yönetim paneline (**cPanel** veya **Plesk**) girin.
2. **Dosya Yöneticisine (File Manager) Girin:**
   - `public_html` (veya `httpdocs`) klasörünü açın.
3. **Site Dosyalarını Yükleyin:**
   - Masaüstünüzdeki `Yinarktive Studios Web` klasörünün içindeki tüm dosyaları (`index.html`, `styles.css`, `app.js`, `.htaccess`, `sitemap.xml`, `robots.txt` ve `assets` klasörü) `public_html` içine yükleyin.
4. **SSL Sertifikası (HTTPS) Aktifleştirin:**
   - cPanel üzerinden **"Let's Encrypt SSL"** veya **"SSL/TLS Durumu"** bölümüne girip `yinarktivestudios.com.tr` ve `www.yinarktivestudios.com.tr` için ücretsiz SSL'i etkinleştirin.
   - `.htaccess` dosyamız otomatik olarak tüm trafiği güvenli `https://` protokolüne ve `www` olmayan ana adrese yönlendirecektir.

---

### Seçenek 2: Ücretsiz Global CDN ile Yayınlamak (Cloudflare Pages veya Vercel - En Hızlı & En Modern)

Siteniz saf HTML5, CSS3 ve JavaScript olduğu için Cloudflare Pages veya Vercel üzerinde **tamamen ücretsiz, sıfır sunucu maliyetiyle, anında açılan global CDN ve otomatik ücretsiz SSL** ile yayınlanabilir.

1. **Vercel veya Cloudflare Pages'e Yükleme:**
   - Klasörü sürükleyip bırakarak (veya GitHub üzerinden) 1 dakikada yayına alabilirsiniz.
2. **Turkticaret.net DNS Yönetimi:**
   - Turkticaret.net Müşteri Paneli > **Alan Adı Yönetimi** > `yinarktivestudios.com.tr` > **DNS Yönetimi** ekranına gelin.
   - **A Kaydı:** `@` -> Sağlayıcının verdiği IP adresi (Örn: Vercel için `76.76.21.21`).
   - **CNAME Kaydı:** `www` -> `yinarktivestudios.com.tr` (veya sağlayıcının verdiği CNAME).
3. **Yönlendirme:**
   - `www.yinarktivestudios.com.tr` adresine giren kullanıcılar otomatik olarak ana `yinarktivestudios.com.tr` adresine yönlenir.

---

## ✉️ 3. İletişim ve E-posta Entegrasyonu

- Web sitesindeki tüm iş birliği ve sponsorluk butonları `yinarktivestudios@gmail.com` adresine önceden yapılandırılmış konu ve içerik taslağıyla e-posta açar.
- İleride Turkticaret.net üzerinden kurumsal e-posta (örneğin `iletisim@yinarktivestudios.com.tr`) açtığınızda; `index.html` ve `app.js` dosyalarında `yinarktivestudios@gmail.com` yazan yerleri tek arama-değiştirmeyle güncelleyebilirsiniz.
