# PyNotepad++

PyQt6 tabanlı, çoklu sekme destekli masaüstü metin ve kod editörü.

## Özellikler

- **Çoklu Sekme** — Aynı anda birden fazla dosya üzerinde çalışma
- **Sözdizimi Vurgulama** — Python, JavaScript, HTML, CSS, JSON ve daha fazlası
- **Tema Desteği** — Light, Dark, Monokai, Dracula ve更多 tema seçeneği
- **Bul ve Değiştir** — Regex destekli gelişmiş arama
- **Kod Biçimlendirme** — Otomatik girintileme ve biçimlendirme
- **Dosya Gezgini** — Proje klasörünü tarayıcıda gezinme
- **Regex Test** — Düzenli ifadeleri gerçek zamanlı test etme
- **Pomodoro Zamanlayıcı** — Odaklanma yardımcısı
- **Mini Harita** — Kodun genel görünümü
- **Satır Numaraları** — Editör satır numaralandırma
- **Eklenti Desteği** — Özelleştirilebilir eklenti sistemi

## Kurulum

```bash
# Depoyu klonlayın
git clone https://github.com/KullaniciAdi/pynotepad.git
cd pynotepad

# Bağımlılıkları yükleyin
pip install -r requirements.txt

# Uygulamayı başlatın
python main.py
```

## Kullanım

```bash
python main.py
```

Uygulama başlatıldığında:
- `Ctrl+N` — Yeni dosya
- `Ctrl+O` — Dosya aç
- `Ctrl+S` — Kaydet
- `Ctrl+Shift+S` — Farklı kaydet
- `Ctrl+Z` — Geri al
- `Ctrl+Y` — İleri al
- `Ctrl+F` — Bul
- `Ctrl+H` — Bul ve değiştir
- `Ctrl+P` — Pomodoro zamanlayıcı

## PyInstaller ile Paketleme

Tek dosya olarak paketlemek için:

```bash
pyinstaller pyinstaller_onefile.spec
```

Çıktı `dist/` klasöründe oluşturulacaktır.

## Gereksinimler

- Python 3.8+
- PyQt6

## Lisans

MIT Lisansı
