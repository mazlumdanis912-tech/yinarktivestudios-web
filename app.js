/**
 * YİNARKTİVE STUDİOS — 3D Glassmorphic İnteraktif İstemci Mantığı
 * Domain: yinarktivestudios.com.tr
 */

const ARTICLES = {
  'mlbb-screenshots': {
    tag: 'PROJE GÖRSEL ALANI · ŞEFFAFLIK REHBERİ',
    title: 'MLBB Hub Gerçek Ekran Görüntüsü Vitrin Alanı',
    body: `
      <p>Sitemizde <strong>MLBB Hub</strong> için telif hakkı belirsiz karakter çizimleri veya sahte uygulama ekran görüntüleri kullanılmamıştır. Vitrin kartındaki görsel, stüdyomuzun özgün 3B konsept çalışmasıdır.</p>
      <h3>Gerçek Cihaz Ekran Görüntülerinizi Nasıl Ekleyebilirsiniz?</h3>
      <ul>
        <li>Telefonunuzdan aldığınız gerçek <strong>MLBB Hub</strong> ekran görüntülerini (<code>.jpg</code> veya <code>.png</code>) <code>assets/</code> klasörüne ekleyerek doğrudan bu alanda sergileyebilirsiniz.</li>
        <li>Ziyaretçileriniz şu anda <strong><a href="https://play.google.com/apps/testing/com.mlbbhub.app" target="_blank" rel="noopener noreferrer" style="color:#e9d5ff;text-decoration:underline">Google Play Testine Katıl ↗</a></strong> düğmesine tıklayarak gerçek uygulamayı Android cihazlarına indirip deneyimleyebilir.</li>
      </ul>
    `
  },
  'guide-systems': {
    tag: 'GELİŞTİRME SİSTEMLERİ · MOTORLAR & ÇATILAR',
    title: 'Unity, Godot, Unreal Engine ve Flutter: Doğru Aracı Seçmek',
    body: `
      <p>Yeni bir mobil oyun veya uygulama projesine başlarken seçeceğiniz geliştirme motoru, üretim hızınızı ve cihaz uyumluluğunuzu doğrudan belirler.</p>
      <h3>1. Unity (2D / 3D Mobil Oyunlar)</h3>
      <p>Geniş paket ekosistemi, C# tabanlı esnek mimarisi ve mobil reklam/analitik SDK'larıyla (AdMob, Firebase) olgunlaşmış uyumu sayesinde ticari mobil oyunlarda en yaygın tercihtir.</p>
      <h3>2. Godot Engine (Bağımsız & Hafif Oyunlar)</h3>
      <p>Tamamen açık kaynaklı yapısı, sıfır lisans maliyeti ve saniyeler içinde açılan hafif editörüyle özellikle 2D ve stilize 3D bağımsız projelerde olağanüstü hız sağlar.</p>
      <h3>3. Unreal Engine (Yüksek Görsel Kalite)</h3>
      <p>Gelişmiş ışıklandırma ve Blueprint görsel programlama gücü sunar; ancak düşük donanımlı mobil cihazlar için dikkatli doku ve shader optimizasyonu gerektirir.</p>
      <h3>4. Flutter & React Native / Expo (Oyuncu Topluluk ve Rehber Uygulamaları)</h3>
      <p>Topluluk merkezleri, rehber uygulamaları ve gerçek zamanlı etkileşim platformlarında (örneğin <strong>MLBB Hub</strong>) çapraz platform çatılar native performansı hızlı arayüz güncellemeleriyle birleştirir.</p>
    `
  },
  'guide-languages': {
    tag: 'YAZILIM DİLLERİ · KOD & MİMARİ',
    title: 'Kotlin, Swift, Dart ve C#: Hangi Dille Başlamalı?',
    body: `
      <p>Dil seçimi, hedeflediğiniz platform ve kullandığınız geliştirme motoruyla el ele yürür:</p>
      <ul>
        <li><strong>C#:</strong> Unity ile oyun geliştirmenin temel dilidir. Nesne yönelimli yapısı, güçlü tip güvenliği ve temiz söz dizimi ile oyun mekaniği kurgulamak için idealdir.</li>
        <li><strong>Kotlin:</strong> Modern Android geliştirmenin resmi dilidir. Coroutines yapısı sayesinde ağ ve veritabanı işlemlerinde ekran donmalarını (ANR) önler.</li>
        <li><strong>Swift:</strong> iOS ve Apple ekosistemi için yüksek performanslı, güvenli ve SwiftUI ile modern arayüzler kurmayı sağlayan dildir.</li>
        <li><strong>Dart & TypeScript:</strong> Çapraz platform uygulama geliştirmede (Flutter ve React Native) tek kod tabanıyla hem Android hem iOS çıktısı üretmeyi sağlar.</li>
      </ul>
    `
  },
  'guide-design': {
    tag: 'OYUN VE UYGULAMA TASARIMI · UX & CORE LOOP',
    title: 'Kullanıcı Deneyimi, Oyun Döngüsü ve Arayüz İlkeleri',
    body: `
      <p>İyi bir mobil ürün, ilk 30 saniye içinde kullanıcıya ne sunduğunu hiçbir karmaşaya yer bırakmadan anlatabilmelidir.</p>
      <h3>Temel Oyun Döngüsü (Core Loop)</h3>
      <p>Oyuncunun tekrar tekrar yaptığı ana eylem (keşfet → uygula → ödül/geri bildirim al → geliştir) hem tatmin edici hem de kısa mobil oturumlara uygun olmalıdır.</p>
      <h3>Mobil Ekranlarda Başparmak Ergonomisi</h3>
      <ul>
        <li>Birincil etkileşim düğmeleri ekranın alt ve orta erişim bölgesinde yer almalıdır.</li>
        <li>Koyu arka plan üzerinde yüksek kontrastlı vurgu renkleri ve ferah kart aralıkları okunabilirliği artırır.</li>
      </ul>
    `
  },
  'guide-publishing': {
    tag: 'YAYINLAMA VE MAĞAZALAR · GOOGLE PLAY SÜRECİ',
    title: 'Test, Mağaza Sayfası Hazırlığı ve Yayına Çıkış Rehberi',
    body: `
      <p>Uygulamayı kodlamak yolculuğun yarısıdır; diğer yarısı mağaza standartlarını eksiksiz karşılayarak kullanıcıya ulaşmaktır.</p>
      <h3>1. Google Play Kapalı Test Süreci</h3>
      <p>Bireysel geliştirici hesaplarında uygulamanın üretime (herkese açık yayına) geçebilmesi için en az 12 aktif test kullanıcısıyla 14 gün boyunca kesintisiz test edilmesi gerekir. Bu süreçte hata düzeltme güncellemeleri yayınlamak sayacı sıfırlamaz, aksine ürün kalitesini kanıtlar.</p>
      <h3>2. Mağaza Sayfası ve Politikalar</h3>
      <ul>
        <li><strong>AAB Paketi ve İmzalama:</strong> Sürüm kodları (<code>versionCode</code>) her güncellemede düzenli artırılmalı ve üretim anahtarıyla imzalanmalıdır.</li>
        <li><strong>Gizlilik ve Çocuk Güvenliği Politikası:</strong> Açıkça erişilebilir bir web sayfası üzerinden veri işleme kuralları beyan edilmelidir.</li>
        <li><strong>Derin Bağlantı (Deep Link) Temizliği:</strong> Manifest dosyasında yalnızca uygulamaya ait özel şemalar veya doğrulanmış alan adları bulunmalıdır.</li>
      </ul>
    `
  },
  'guide-errors': {
    tag: 'SORUN GİDERME · SIK YAPILAN HATALAR',
    title: 'Mobil Geliştirmede Sık Yapılan Hatalar ve Pratik Çözümleri',
    body: `
      <p>Geliştirme ve kapalı test aşamalarında en sık karşılaşılan teknik sorunlar ve kanıtlanmış çözümleri:</p>
      <ol>
        <li><strong>E-Posta Doğrulama (OTP) Gecikmeleri:</strong> Üretim derlemelerinde yerel test sunucusu (localhost) zaman aşımı beklemelerini devre dışı bırakıp doğrudan hızlı OTP kanalını tetikleyin.</li>
        <li><strong>Banner Reklamların Kaybolması (No-Fill):</strong> Reklam yenileme sırasında anlık stok bulunamadığında (Error Code 3) bileşeni tamamen yok etmek yerine güvenli geri çekilme (fallback) ve yeniden deneme sayacı kullanın.</li>
        <li><strong>Manifest İzin ve Domain Çakışmaları:</strong> Kullanılmayan mikrofon/rehber izinlerini ve doğrulanmamış web host tanımlarını <code>AndroidManifest.xml</code> içinden temizleyin.</li>
      </ol>
    `
  },
  'guide-growth': {
    tag: 'GELİR VE BÜYÜME · MONETİZASYON',
    title: 'Reklam, Uygulama İçi Satın Alma ve Sponsorluk Modelleri',
    body: `
      <p>Sürdürülebilir bir stüdyo ekonomisi kurarken kullanıcı güvenini korumak en birinci önceliktir.</p>
      <h3>1. AdMob ve Uygulama İçi Reklamlar</h3>
      <p>İçerik akışını kapatmayan sabit banner yerleşimleri kullanın. Kapalı test aşamasında geçersiz trafik cezasından korunmak için test reklamı korumasını aktif tutun; uygulama herkese açık yayına geçtiğinde mağaza bağlantısını eşleştirerek canlı reklamlara geçin.</p>
      <h3>2. Sponsorluk ve Marka İş Birlikleri</h3>
      <p>Niş oyuncu topluluklarına hitap eden uygulamalarda, doğrudan marka sponsorlukları ve topluluk etkinlikleri hem yüksek gelir hem de prestij sağlar.</p>
    `
  },
  'news-retention': {
    tag: 'MOBİL OYUN GÜNDEMİ · ANALİZ',
    title: 'Mobil Oyunlarda Oyuncuyu Elde Tutan Deneyimler Nasıl Tasarlanıyor?',
    body: `
      <p>Mobil mağazalarda her gün binlerce yeni uygulama yayınlanırken, oyuncunun bir uygulamaya geri dönmesini sağlayan temel unsur <strong>güncellik ve topluluk bağıdır</strong>.</p>
      <p>Rekabetçi oyunlarda meta sürekli değişir. Oyunculara güncel eşya dizilimlerini, anlaşılır rehberleri ve kendi fikirlerini paylaşabilecekleri etkileşimli yorum/yanıt alanlarını sunmak, tek yönlü bir aracı yaşayan bir topluluk merkezine dönüştürür.</p>
    `
  },
  'news-store-checklist': {
    tag: 'MOBİL OYUN GÜNDEMİ · MAĞAZA REHBERİ',
    title: 'Yayın Öncesi Mağaza Kontrol Listesi',
    body: `
      <p>Yeni bir sürümü incelemeye göndermeden önce kontrol edilmesi gereken temel liste:</p>
      <ul>
        <li>Eski sürüm paketlerinin (APK/AAB) sürüm taslağından kaldırılıp yalnızca en yüksek <code>versionCode</code> paketinin bırakılması.</li>
        <li>Veri güvenliği formu ile uygulamanın kullandığı SDK'ların (ör. AdMob, kimlik doğrulama) birbiriyle tutarlı olması.</li>
        <li>Farklı dil seçeneklerinin ve şifre sıfırlama gibi kritik kullanıcı akışlarının gerçek cihazda doğrulanması.</li>
      </ul>
    `
  },
  'news-prototyping': {
    tag: 'MOBİL OYUN GÜNDEMİ · ÜRETİM SÜRECİ',
    title: 'Yeni Bir Mobil Oyun Fikrini Hızlıca Prototiplemenin Yolları',
    body: `
      <p>Aylarca grafik ve yan özellik üretmek yerine önce çekirdek mekaniği (veya uygulamanın ana değer önerisini) çalışan en yalın haliyle inşa edin. Erken aşamada gerçek kullanıcılarla yapılan kapalı testler, hangi özelliğin gerçekten sevildiğini en doğru şekilde gösterir.</p>
    `
  }
};

document.addEventListener('DOMContentLoaded', () => {
  // 1. Sticky Header & Mobil Menü
  const header = document.getElementById('siteHeader');
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const navLinks = document.getElementById('navLinks');

  window.addEventListener('scroll', () => {
    if (window.scrollY > 24) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  });

  if (mobileMenuBtn && navLinks) {
    mobileMenuBtn.addEventListener('click', () => {
      navLinks.classList.toggle('active');
      mobileMenuBtn.textContent = navLinks.classList.contains('active') ? '✕' : '☰';
    });

    navLinks.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => {
        navLinks.classList.remove('active');
        mobileMenuBtn.textContent = '☰';
      });
    });
  }

  // 2. Rehber Kategori Filtreleme & Yüzen Cam Arama Çubuğu
  const filterBtns = document.querySelectorAll('.filter-pill-btn');
  const guideCards = document.querySelectorAll('.guide-glass-card');
  const searchInput = document.getElementById('globalSearchInput');
  const categorySelect = document.getElementById('globalCategorySelect');
  const heroSearchForm = document.getElementById('heroSearchForm');
  const quickSearchBtn = document.getElementById('quickSearchBtn');

  function applyFilter(category, query = '') {
    const cleanQuery = query.trim().toLowerCase();

    filterBtns.forEach(btn => {
      btn.classList.toggle('active', btn.getAttribute('data-filter') === category);
    });

    guideCards.forEach(card => {
      const cardCat = card.getAttribute('data-category');
      const cardText = card.textContent.toLowerCase();
      const matchesCat = category === 'all' || cardCat === category;
      const matchesQuery = !cleanQuery || cardText.includes(cleanQuery);

      card.style.display = (matchesCat && matchesQuery) ? 'flex' : 'none';
    });
  }

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const cat = btn.getAttribute('data-filter');
      if (categorySelect) categorySelect.value = cat === 'news' ? 'all' : cat;
      applyFilter(cat, searchInput ? searchInput.value : '');
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', () => {
      const cat = categorySelect ? categorySelect.value : 'all';
      applyFilter(cat, searchInput.value);
    });
  }

  if (categorySelect) {
    categorySelect.addEventListener('change', () => {
      if (categorySelect.value === 'youtube') {
        const ytSection = document.getElementById('youtube-otomasyon');
        if (ytSection) ytSection.scrollIntoView({ behavior: 'smooth' });
        return;
      }
      applyFilter(categorySelect.value, searchInput ? searchInput.value : '');
      const target = document.getElementById('rehberler');
      if (target) target.scrollIntoView({ behavior: 'smooth' });
    });
  }

  if (heroSearchForm) {
    heroSearchForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const q = (searchInput ? searchInput.value : '').trim().toLowerCase();
      if (
        (categorySelect && categorySelect.value === 'youtube') ||
        q.includes('youtube') || q.includes('otomasyon') || q.includes('visualizer') || q.includes('shorts') || q.includes('music')
      ) {
        const ytSection = document.getElementById('youtube-otomasyon');
        if (ytSection) ytSection.scrollIntoView({ behavior: 'smooth' });
        return;
      }
      const cat = categorySelect ? categorySelect.value : 'all';
      applyFilter(cat, searchInput ? searchInput.value : '');
      const target = document.getElementById('rehberler');
      if (target) target.scrollIntoView({ behavior: 'smooth' });
    });
  }

  if (quickSearchBtn && searchInput) {
    quickSearchBtn.addEventListener('click', () => {
      searchInput.focus();
      searchInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  }

  // 3. Rehber & Gündem Okuma Penceresi (Modal)
  const modal = document.getElementById('articleModal');
  const modalTag = document.getElementById('modalTag');
  const modalTitle = document.getElementById('modalTitle');
  const modalBody = document.getElementById('modalBody');
  const modalClose = document.getElementById('modalClose');

  function openArticle(key) {
    const item = ARTICLES[key];
    if (!item || !modal) return;
    modalTag.textContent = item.tag;
    modalTitle.textContent = item.title;
    modalBody.innerHTML = item.body;
    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  function closeArticle() {
    if (!modal) return;
    modal.classList.remove('open');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('[data-article]').forEach(el => {
    el.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      openArticle(el.getAttribute('data-article'));
    });
  });

  if (modalClose) modalClose.addEventListener('click', closeArticle);
  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeArticle();
    });
  }
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeArticle();
  });

  // 4. İletişim Formu -> yinarktivestudios@gmail.com E-Posta Taslağı
  const contactForm = document.getElementById('contactForm');
  const feedback = document.getElementById('formFeedback');

  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('senderName').value.trim();
      const email = document.getElementById('senderEmail').value.trim();
      const topic = document.getElementById('topicSelect').value;
      const msg = document.getElementById('messageBody').value.trim();

      const subject = encodeURIComponent(`[YİNARKTİVE STUDİOS] ${topic} — ${name}`);
      const body = encodeURIComponent(
        `Merhaba YİNARKTİVE STUDİOS Ekibi,\n\n` +
        `Ad / Marka: ${name}\n` +
        `E-Posta: ${email}\n` +
        `Konu: ${topic}\n\n` +
        `Mesaj:\n${msg}\n\n` +
        `---\nyinarktivestudios.com.tr üzerinden gönderildi.`
      );

      if (feedback) {
        feedback.style.display = 'block';
        feedback.textContent = '✓ E-posta taslağınız açılıyor (yinarktivestudios@gmail.com)...';
      }

      window.location.href = `mailto:yinarktivestudios@gmail.com?subject=${subject}&body=${body}`;
    });
  }
});
