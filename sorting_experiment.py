import time
import random
import sys
import string

sys.setrecursionlimit(20000)

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2] 
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def generate_data(size, structure="random", data_type="int"):
    if data_type == "int":
        base = [random.randint(0, size) for _ in range(size)]
    elif data_type == "float":
        base = [random.uniform(0.0, size * 1.0) for _ in range(size)]
    elif data_type == "string":
        base = [''.join(random.choices(string.ascii_lowercase, k=5)) for _ in range(size)]
    
    if structure == "random":
        return base
    elif structure == "sorted":
        return sorted(base)
    elif structure == "reverse":
        return sorted(base, reverse=True)
    elif structure == "almost_sorted":
        arr = sorted(base)
        swaps = max(1, int(size * 0.02)) 
        for _ in range(swaps):
            idx1, idx2 = random.randint(0, size-1), random.randint(0, size-1)
            arr[idx1], arr[idx2] = arr[idx2], arr[idx1]
        return arr
    elif structure == "mixed":
        half = size // 2
        return sorted(base[:half]) + base[half:]
    elif structure == "flat":
        if data_type == "int": return [random.choice([1, 2, 3]) for _ in range(size)]
        elif data_type == "float": return [random.choice([1.1, 2.2, 3.3]) for _ in range(size)]
        elif data_type == "string": return [random.choice(["apple", "banana", "cherry"]) for _ in range(size)]

def run_experiment():
    sizes = [10, 50, 1000, 10000, 100000, 1000000] 
    data_types = ["int", "float", "string"]
    structures = ["random", "sorted", "reverse", "almost_sorted", "mixed", "flat"]
    
    algorithms = {
        "Bubble": bubble_sort,
        "Insertion": insertion_sort,
        "Merge": merge_sort,
        "Quick": quick_sort
    }

    print(f"{'Algorithm':<18} | {'Type':<6} | {'Size':<6} | {'Structure':<15} | {'Reps':<6} | {'Total Time (s)'}")
    print("-" * 80)

    for size in sizes:
        for dtype in data_types:
            for structure in structures:
                base_data = generate_data(size, structure, dtype)
                repetitions = 1000 if size <= 100 else 1
                
                for algo_name, algo_func in algorithms.items():
                    if size > 10000 and algo_name in ["Bubble", "Insertion"]:
                        continue
                    
                    total_time = 0.0
                    
                    for _ in range(repetitions):
                        data_copy = base_data.copy()
                        start_time = time.perf_counter()
                        algo_func(data_copy)
                        total_time += (time.perf_counter() - start_time)
                    
                    print(f"{algo_name:<18} | {dtype:<6} | {size:<6} | {structure:<15} | {repetitions:<6} | {total_time:.6f}")

if __name__ == "__main__":
    run_experiment()