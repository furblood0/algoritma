# 🔄 Sorting Algorithms Performance Analysis

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-orange.svg)](https://pypi.org/project/PyQt5/)

Bu proje, farklı sıralama algoritmalarının performans analizini yapan kapsamlı bir Python uygulamasıdır. Beş farklı sıralama algoritmasını karşılaştırarak, zaman ve bellek kullanımı açısından detaylı analizler sunar.

## 📋 İçindekiler

- [Proje Hakkında](#-proje-hakkında)
- [Özellikler](#-özellikler)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Proje Yapısı](#-proje-yapısı)
- [Algoritma Karmaşıklıkları](#-algoritma-karmaşıklıkları)
- [Ekran Görüntüleri](#-ekran-görüntüleri)
- [Katkıda Bulunma](#-katkıda-bulunma)
- [Lisans](#-lisans)

## 🎯 Proje Hakkında

Bu proje, aşağıdaki beş popüler sıralama algoritmasının performansını karşılaştırmalı olarak analiz eder:

1. **Quick Sort** - Böl ve fethet yaklaşımı ile çalışan hızlı sıralama algoritması
2. **Heap Sort** - Heap veri yapısını kullanan kararlı performanslı algoritma
3. **Shell Sort** - Insertion sort'un geliştirilmiş versiyonu
4. **Merge Sort** - Kararlı ve öngörülebilir performans sunan algoritma
5. **Radix Sort** - Sayısal veriler için özel olarak optimize edilmiş algoritma

Her algoritma farklı veri setleri (rastgele, kısmen sıralı, ters sıralı) üzerinde test edilir ve detaylı performans metrikleri toplanır.

## ✨ Özellikler

- 🚀 **Beş Farklı Algoritma**: Quick Sort, Heap Sort, Shell Sort, Merge Sort ve Radix Sort implementasyonları
- ⏱️ **Performans Ölçümü**: Zaman ve bellek kullanımı detaylı şekilde ölçülür
- 📊 **Çoklu Veri Seti Desteği**: Rastgele, kısmen sıralı ve ters sıralı veri setleri ile test
- 🖥️ **Modern GUI**: PyQt5 ile geliştirilmiş kullanıcı dostu grafiksel arayüz
- 📈 **Görselleştirme**: Algoritma performanslarını karşılaştıran grafikler ve çizelgeler
- 🔍 **Detaylı Analiz**: İstatistiksel analiz ve algoritma karşılaştırmaları
- 🎨 **Modern Tasarım**: Fusion stili ile modern ve temiz kullanıcı arayüzü

## 🚀 Kurulum

### Gereksinimler

- **Python** 3.8 veya üzeri
- **pip** (Python paket yöneticisi)
- **Git** (projeyi klonlamak için)

### Adımlar

1. **Projeyi klonlayın:**
```bash
git clone https://github.com/KULLANICI_ADINIZ/algoritma.git
cd algoritma
```

2. **Gerekli paketleri yükleyin:**
```bash
pip install -r requirements.txt
```

### Kurulum Doğrulama

Kurulumun başarılı olduğunu kontrol etmek için:

```bash
python main.py
```

Eğer GUI penceresi açılırsa, kurulum başarılıdır! 🎉

## 💻 Kullanım

### GUI ile Çalıştırma (Önerilen)

Ana programı çalıştırmak için:

```bash
python main.py
```

Bu komut grafiksel kullanıcı arayüzünü açacaktır. GUI'de şunları yapabilirsiniz:

- 📏 **Veri Boyutu Seçimi**: 1,000 / 10,000 / 100,000 veya özel boyut
- 🔀 **Veri Tipi Seçimi**: Rastgele, kısmen sıralı, ters sıralı
- ✅ **Algoritma Seçimi**: Test edilecek algoritmaları seçin/seçimini kaldırın
- ▶️ **Test Çalıştırma**: Testleri başlatın ve sonuçları gerçek zamanlı görüntüleyin
- 📊 **Sonuç Görüntüleme**: Grafikler ve istatistikler ile sonuçları inceleyin


## 📁 Proje Yapısı

```
algoritma/
├── algorithms/              # Sıralama algoritmaları
│   ├── __init__.py
│   ├── quick_sort.py       # Quick Sort implementasyonu
│   ├── heap_sort.py        # Heap Sort implementasyonu
│   ├── shell_sort.py       # Shell Sort implementasyonu
│   ├── merge_sort.py       # Merge Sort implementasyonu
│   └── radix_sort.py       # Radix Sort implementasyonu
│
├── test_framework/         # Test ve ölçüm framework'ü
│   ├── __init__.py
│   ├── data_generator.py   # Test verisi oluşturucu
│   ├── performance_tester.py  # Performans ölçüm aracı
│   └── test_runner.py      # Test yürütücü
│
├── gui/                    # Kullanıcı arayüzü
│   ├── __init__.py
│   └── main_window.py      # Ana GUI penceresi
│
├── analysis/               # Analiz ve görselleştirme
│   ├── __init__.py
│   ├── data_analyzer.py    # Veri analiz modülü
│   ├── visualizer.py       # Grafik oluşturucu
│   └── report_generator.py # Rapor oluşturucu (opsiyonel)
│
├── results/                # Test sonuçları (JSON formatında)
├── reports/                # Proje raporları (manuel olarak eklenir)
│
├── main.py                 # Ana program giriş noktası
├── requirements.txt        # Python bağımlılıkları
├── .gitignore             # Git ignore dosyası
└── README.md              # Bu dosya
```

## 📊 Algoritma Karmaşıklıkları

Aşağıdaki tablo, implementasyonu yapılan algoritmaların teorik karmaşıklıklarını göstermektedir:

| Algoritma | En İyi Durum | Ortalama Durum | En Kötü Durum | Alan Karmaşıklığı | Yerinde Sıralama |
|-----------|--------------|----------------|---------------|-------------------|------------------|
| **Quick Sort** | O(n log n) | O(n log n) | O(n²) | O(log n) | ✅ Evet |
| **Heap Sort** | O(n log n) | O(n log n) | O(n log n) | O(1) | ✅ Evet |
| **Shell Sort** | O(n log n) | O(n^1.5) | O(n²) | O(1) | ✅ Evet |
| **Merge Sort** | O(n log n) | O(n log n) | O(n log n) | O(n) | ❌ Hayır |
| **Radix Sort** | O(d×n) | O(d×n) | O(d×n) | O(n+k) | ❌ Hayır |

**Notlar:**
- `d`: Radix Sort için basamak sayısı
- `k`: Radix Sort için sayı aralığı
- Yerinde sıralama: O(1) ekstra bellek kullanımı

## 📈 Sonuçlar ve Analiz

### Sonuç Dosyaları

Test sonuçları `results/` klasörüne JSON formatında otomatik olarak kaydedilir. Her test sonucu şu bilgileri içerir:

- ⏱️ Her algoritma için ortalama, minimum ve maksimum çalışma süreleri
- 💾 Bellek kullanım istatistikleri
- 📊 Farklı veri boyutları için performans metrikleri
- 🔄 Test iterasyon sayısı ve veri tipi bilgileri

## 📸 Ekran Görüntüleri

Proje GUI'sinin ekran görüntüleri yakında eklenecektir.

## 🤝 Katkıda Bulunma

Bu proje eğitim amaçlıdır. Katkıda bulunmak isterseniz:

1. Projeyi fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/yeni-ozellik`)
5. Bir Pull Request oluşturun

## ⚠️ Notlar ve Sınırlamalar

- **Radix Sort**: Yalnızca negatif olmayan tam sayılarla çalışır
- **Performans**: Büyük veri setleri için test süreleri uzun olabilir
- **Donanım Bağımlılığı**: Sonuçlar sistem donanımına bağlı olarak değişebilir
- **Bellek Kullanımı**: Çok büyük veri setleri için yeterli RAM gerekir

## 📝 Lisans

Bu proje eğitim amaçlıdır ve Algoritma dersi kapsamında geliştirilmiştir.

