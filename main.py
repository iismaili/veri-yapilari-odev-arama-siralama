# ==========================================
# ARAMA ALGORİTMALARI
# ==========================================

def linear_search(arr, target):
    """Verilen dizide hedef elemanı sırayla arar."""
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    """Sıralı bir dizide hedef elemanı ikiye bölerek arar."""
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# ==========================================
# SIRALAMA ALGORİTMALARI
# ==========================================

def bubble_sort(arr):
    """Bitişik elemanları karşılaştırarak en büyük elemanı sona iter."""
    n = len(arr)
    # Dizinin kopyasını alıyoruz ki orijinal dizi bozulmasın
    sorted_arr = arr.copy()
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
    return sorted_arr


def selection_sort(arr):
    """Her adımda en küçük elemanı bularak başa yerleştirir."""
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if sorted_arr[min_idx] > sorted_arr[j]:
                min_idx = j
        sorted_arr[i], sorted_arr[min_idx] = sorted_arr[min_idx], sorted_arr[i]
    return sorted_arr


def insertion_sort(arr):
    """Elemanları tek tek alıp, sıralı alt dizideki doğru konumuna yerleştirir."""
    sorted_arr = arr.copy()
    for i in range(1, len(sorted_arr)):
        key = sorted_arr[i]
        j = i - 1
        while j >= 0 and key < sorted_arr[j]:
            sorted_arr[j + 1] = sorted_arr[j]
            j -= 1
        sorted_arr[j + 1] = key
    return sorted_arr


def quick_sort(arr):
    """Bir pivot belirleyerek diziyi küçükler ve büyükler olarak ikiye böler (Divide and Conquer)."""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


# ==========================================
# TEST VE ÇALIŞTIRMA (ÖRNEK KULLANIM)
# ==========================================
if __name__ == "__main__":
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"Orijinal Dizi: {test_array}\n")

    # Sıralama Testleri
    print(f"Bubble Sort: {bubble_sort(test_array)}")
    print(f"Selection Sort: {selection_sort(test_array)}")
    print(f"Insertion Sort: {insertion_sort(test_array)}")

    sorted_array = quick_sort(test_array)
    print(f"Quick Sort: {sorted_array}\n")

    # Arama Testleri
    target_value = 22
    # Linear Search için sırasız dizi kullanılabilir
    print(f"Linear Search ile {target_value} aranıyor... İndeks: {linear_search(test_array, target_value)}")

    # Binary Search için dizinin sıralı olması zorunludur
    print(f"Binary Search ile {target_value} aranıyor... İndeks: {binary_search(sorted_array, target_value)}")