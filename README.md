# Veri Yapıları Ödevi – Arama ve Sıralama Algoritmaları 🚀

Bu proje, temel veri yapıları ve algoritmalar dersi kapsamında arama (search) ve sıralama (sort) algoritmalarının mantığını kavramak, Python programlama dili ile implemente etmek ve zaman karmaşıklıklarını (Big-O) analiz etmek amacıyla geliştirilmiştir.

## 📌 Proje İçeriği
Proje kapsamında aşağıdaki algoritmalar kodlanmış ve test edilmiştir:
- **Arama Algoritmaları:** Linear Search, Binary Search
- **Sıralama Algoritmaları:** Bubble Sort, Selection Sort, Insertion Sort, Quick Sort

---

## 🔍 Arama Algoritmalarının Çalışma Mantığı ve Big-O

### 1. Linear Search (Doğrusal Arama)
- **Mantık:** Dizinin başından başlayarak aranan eleman bulunana kadar her elemanı tek tek kontrol eder. Dizi sıralı olmak zorunda değildir.
- **Zaman Karmaşıklığı:** En iyi durum `O(1)`, Ortalama ve En kötü durum `O(n)`.

### 2. Binary Search (İkili Arama)
- **Mantık:** Yalnızca **sıralı dizilerde** çalışır. Dizinin ortasındaki elemana bakar; aranan değer ortadakinden küçükse sol yarıda, büyükse sağ yarıda aramaya devam eder. Bu işlem eleman bulunana kadar diziyi ikiye bölerek sürer.
- **Zaman Karmaşıklığı:** En iyi durum `O(1)`, Ortalama ve En kötü durum `O(log n)`.

---

## 📊 Sıralama Algoritmalarının Çalışma Mantığı ve Karşılaştırması

| Algoritma | Çalışma Mantığı Özeti | En İyi Durum | En Kötü Durum |
| :--- | :--- | :--- | :--- |
| **Bubble Sort** | Yan yana olan iki elemanı karşılaştırır ve sırası yanlışsa yer değiştirir. Her geçişte en büyük eleman sona "baloncuk" gibi yükselir. | O(n) | O(n²) |
| **Selection Sort**| Dizi üzerinde gezinerek en küçük elemanı bulur ve dizinin başındaki eleman ile yer değiştirir. | O(n²) | O(n²) |
| **Insertion Sort**| Elemanları tek tek ele alır ve daha önce sıralanmış olan alt dizideki uygun pozisyonuna araya ekleyerek ilerler. | O(n) | O(n²) |
| **Quick Sort** | "Parçala ve Fethet" (Divide & Conquer) mantığıyla çalışır. Bir 'pivot' seçer, küçükleri sola büyükleri sağa atar ve rekürsif olarak devam eder. | O(n log n) | O(n²) |

**Algoritmaların Karşılaştırılması:**
* Küçük veri setlerinde **Insertion Sort**, diğer `O(n²)` algoritmalara göre daha hızlı çalışır ve implementasyonu kolaydır.
* Büyük veri setlerinde **Quick Sort** açık ara en verimli algoritmadır, ortalama durumda `O(n log n)` performans gösterir.
* **Bubble Sort** ve **Selection Sort** eğitim amaçlı öğretilir, büyük projelerde performans sorunları yaratacağı için tercih edilmez.

---

## 💻 Kodlar Nasıl Çalıştırılır?

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyebilirsiniz:

1. Bu depoyu bilgisayarınıza klonlayın:
   ```bash
   git clone [https://github.com/iismaili/veri-yapilari-odev-arama-siralama.git)