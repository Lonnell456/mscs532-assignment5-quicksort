# benchmark script
from __future__ import annotations
import random, time
from typing import Callable, List
from quicksort import quicksort, randomized_quicksort

def generate_random_list(n): return [random.randint(0,10**6) for _ in range(n)]
def generate_sorted_list(n): return list(range(n))
def generate_reverse_sorted_list(n): return list(range(n,0,-1))

def time_algorithm(func, data, repeats=3):
    times=[]
    for _ in range(repeats):
        arr = list(data)
        start=time.perf_counter()
        func(arr)
        end=time.perf_counter()
        times.append(end-start)
    return sum(times)/len(times)

def run_benchmarks():
    sizes=[1000,5000,10000]
    dists=[("Random",generate_random_list),
           ("Sorted",generate_sorted_list),
           ("Reverse",generate_reverse_sorted_list)]
    for n in sizes:
        print(f"n={n}")
        for name,gen in dists:
            data=gen(n)
            t1=time_algorithm(quicksort,data)
            t2=time_algorithm(randomized_quicksort,data)
            print(name,t1,t2)

if __name__=='__main__':
    run_benchmarks()
