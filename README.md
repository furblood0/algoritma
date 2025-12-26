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

Veya ZIP olarak indirip açabilirsiniz.

2. **Sanal ortam oluşturun (önerilir):**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Gerekli paketleri yükleyin:**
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
- 🔄 **İterasyon Sayısı**: Test tekrar sayısını ayarlayın (daha doğru sonuçlar için)
- ▶️ **Test Çalıştırma**: Testleri başlatın ve sonuçları gerçek zamanlı görüntüleyin
- 📊 **Sonuç Görüntüleme**: Grafikler ve istatistikler ile sonuçları inceleyin

### Komut Satırı ile Test

Test framework'ü doğrudan Python kodundan da kullanabilirsiniz:

```python
from algorithms import quick_sort, heap_sort, merge_sort, shell_sort, radix_sort
from test_framework import TestRunner, DataGenerator

# Algoritmaları tanımla
algorithms = {
    'quick_sort': quick_sort,
    'heap_sort': heap_sort,
    'merge_sort': merge_sort,
    'shell_sort': shell_sort,
    'radix_sort': radix_sort
}

# Test runner oluştur
runner = TestRunner(algorithms)

# Testleri çalıştır
sizes = [1000, 10000, 100000]
results = runner.run_test_suite(sizes, iterations=5)

# Sonuçları görüntüle
print(results)
```

### Tek Bir Algoritma Test Etme

Belirli bir algoritmayı test etmek için:

```python
from algorithms import quick_sort
from test_framework import DataGenerator, PerformanceTester

# Veri oluştur
generator = DataGenerator()
data = generator.generate_random(10000)

# Performans testi
tester = PerformanceTester()
result = tester.test_algorithm(quick_sort, data)

print(f"Zaman: {result['time']:.4f} saniye")
print(f"Bellek: {result['memory']:.2f} MB")
```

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

### Görselleştirme

Test sonuçlarını görselleştirmek için:

```python
from analysis import Visualizer
import json
import glob
import os

# En son sonuç dosyasını bul
result_files = glob.glob('results/test_results_*.json')
if result_files:
    latest_file = max(result_files, key=os.path.getctime)
    
    # Sonuçları yükle
    with open(latest_file, 'r') as f:
        results = json.load(f)
    
    # Görselleştirmeleri oluştur
    visualizer = Visualizer(results)
    visualizer.create_all_visualizations()
    
    print("Görselleştirmeler 'results/' klasörüne kaydedildi!")
```

Oluşturulan grafikler `results/` klasörüne kaydedilir:
- ⏱️ Zaman karşılaştırma grafikleri
- 📊 Veri boyutuna göre performans eğrileri
- 📈 Algoritma karşılaştırma çubuk grafikleri

### Proje Raporları

`reports/` klasörü, proje ile ilgili manuel olarak eklenen dokümantasyon ve raporlar için kullanılır. Kod tarafından otomatik olarak dosya oluşturulmaz.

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

Bu proje eğitim amaçlıdır ve Algoritmalar dersi kapsamında geliştirilmiştir.

## 👥 Katkıda Bulunanlar

- Proje, Algoritmalar dersi kapsamında geliştirilmiştir.

