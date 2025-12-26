# Sorting Algorithms Performance Analysis

Bu proje, farklı sıralama algoritmalarının performans analizini yapan kapsamlı bir Python uygulamasıdır.

## Proje Hakkında

Bu proje, aşağıdaki beş sıralama algoritmasının performansını analiz eder:

1. **Quick Sort**
2. **Heap Sort**
3. **Shell Sort**
4. **Merge Sort**
5. **Radix Sort**

## Özellikler

- ✅ Beş farklı sıralama algoritmasının implementasyonu
- ✅ Zaman ve bellek kullanımı ölçümü
- ✅ Farklı veri seti tipleri (rastgele, kısmen sıralı, ters sıralı)
- ✅ Grafiksel kullanıcı arayüzü (GUI)
- ✅ Performans görselleştirmeleri
- ✅ PDF rapor oluşturma
- ✅ Detaylı analiz ve karşılaştırma

## Kurulum

### Gereksinimler

- Python 3.8 veya üzeri
- pip (Python paket yöneticisi)

### Adımlar

1. Projeyi klonlayın veya indirin:
```bash
cd algoritma
```

2. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

## Kullanım

### GUI ile Çalıştırma

Ana programı çalıştırmak için:

```bash
python main.py
```

Bu komut grafiksel kullanıcı arayüzünü açacaktır. GUI'de:
- Veri boyutunu seçebilirsiniz (1,000 / 10,000 / 100,000 veya özel)
- Veri tipini seçebilirsiniz (rastgele, kısmen sıralı, ters sıralı)
- Test edilecek algoritmaları seçebilirsiniz
- Test iterasyon sayısını ayarlayabilirsiniz
- Testleri çalıştırabilir ve sonuçları görüntüleyebilirsiniz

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
```

## Proje Yapısı

```
algoritma/
├── algorithms/          # Sıralama algoritmaları
│   ├── quick_sort.py
│   ├── heap_sort.py
│   ├── shell_sort.py
│   ├── merge_sort.py
│   └── radix_sort.py
├── test_framework/      # Test ve ölçüm framework'ü
│   ├── data_generator.py
│   ├── performance_tester.py
│   └── test_runner.py
├── gui/                 # Kullanıcı arayüzü
│   └── main_window.py
├── analysis/            # Analiz ve görselleştirme
│   ├── data_analyzer.py
│   ├── visualizer.py
│   └── report_generator.py
├── data/                # Test verileri
├── results/             # Test sonuçları
├── reports/             # Oluşturulan raporlar
├── main.py              # Ana program
├── requirements.txt     # Python bağımlılıkları
└── README.md           # Bu dosya
```

## Algoritma Karmaşıklıkları

| Algoritma | En İyi | Ortalama | En Kötü | Alan | Yerinde |
|-----------|--------|----------|---------|------|---------|
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | Evet |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | Evet |
| Shell Sort | O(n log n) | O(n^1.5) | O(n²) | O(1) | Evet |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Hayır |
| Radix Sort | O(d*n) | O(d*n) | O(d*n) | O(n+k) | Hayır |

## Sonuçlar

Test sonuçları `results/` klasörüne JSON formatında kaydedilir. Görselleştirmeler ve raporlar da aynı klasörde oluşturulur.

## Görselleştirme

Görselleştirmeler oluşturmak için:

```python
from analysis import Visualizer
import json

# Sonuçları yükle
with open('results/test_results_*.json', 'r') as f:
    results = json.load(f)

# Görselleştirmeleri oluştur
visualizer = Visualizer(results)
visualizer.create_all_visualizations()
```

## Rapor Oluşturma

PDF rapor oluşturmak için:

```python
from analysis import ReportGenerator
import json

# Sonuçları yükle
with open('results/test_results_*.json', 'r') as f:
    results = json.load(f)

# Rapor oluştur
generator = ReportGenerator(results)
generator.generate_report()
```

## Lisans

Bu proje eğitim amaçlıdır.

## Katkıda Bulunanlar

- Proje, Algoritmalar dersi kapsamında geliştirilmiştir.

## Notlar

- Radix Sort yalnızca negatif olmayan tam sayılarla çalışır
- Büyük veri setleri için test süreleri uzun olabilir
- Sonuçlar sistem donanımına bağlı olarak değişebilir

