""" MA3.py

Student:
Mail:
Reviewed by:
Date reviewed:

"""
import random as r
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc

def approximate_pi(n):
    
    x_in, y_in, x_out, y_out = [], [], [], []
    
    for i in range(n):
        x = r.uniform(-1, 1)
        y = r.uniform(-1, 1)
        if x*x + y*y < 1:
            x_in.append(x)
            y_in.append(y)
        else:
            x_out.append(x)
            y_out.append(y)
            
    plt.scatter(x_in, y_in, color = 'red')
    plt.scatter(x_out, y_out, color='blue')
    plt.axis('equal')
    plt.grid()
    plt.savefig(f"MA4_1_1_{n}.png", dpi=150)
    plt.show()
    
    n_c = len(x_in) #Could just use a counter here 
    
    return 4* n_c / n

# def sphere_volume(n, d):
#     points = {}
#     order = [f"x_{i+1}" for i in range(d)]
    
#     for i in range(d):
#         points[f"x_{i+1}"] = [r.uniform(-1, 1) for _ in range(n)] #List comprehension
    
#     count_inside = 0
        
#     coordinates = zip(*[points[k] for k in order]) #Iterator object. use list() to obtain list.
        
#     for point in coordinates:
#         if sum(x*x for x in point) <= 1:
#             count_inside += 1
    
#     volume = 2**d * count_inside / n

#     return volume

def sphere_volume(n, d):

    count_inside = 0
    for j in range(n):
        s = sum((r.uniform(-1, 1))**2 for _ in range(d))
        if s <= 1:
            count_inside += 1

    volume = 2**d * count_inside / n

    return volume

def hypersphere_exact(n,d):
    exact_volume = lambda d : m.pi**(d/2) / m.gamma((d/2) + 1)
    return exact_volume(d)

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np):
    
    with future.ProcessPoolExecutor(max_workers=np) as ex:
        futures = [ex.submit(sphere_volume, n, d) for _ in range(np)]
        results = [f.result() for f in futures]

    return mean(results)

#Ex4: parallel code - parallelize actual computations by splitting data
def sphere_volume_parallel2(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    
    base, rem = divmod(n, np) 
    chunks = [base + (1 if i < rem else 0) for i in range(np)] #assures n data points total. 
    dims = [d for i in range(d)] #Cause problems if d < np. Use itertools in that case
    
    with future.ProcessPoolExecutor() as ex:
        results = list(ex.map(sphere_volume, chunks, dims)) 
     
    return mean(results)
    
def main():
    #Ex1
    # dots = [1000, 10000, 100000]
    # for n in dots:
    #     approximate_pi(n)
    # #Ex2
    # n = 100000
    # d = 2
    # sphere_volume(n,d)
    # print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)} m^{d} ")

    # n = 100000
    # d = 11
    # sphere_volume(n,d)
    # print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)} m^{d} ")

    # #Ex3
    n = 100000
    d = 11
    start = pc()
    vols = []
    tasks = 10
    for y in range (tasks):
        vol = sphere_volume(n,d)
        vols.append(vol)
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}. The average volume is {mean(vols)}")
    print("What is parallel time?")
    start = pc()
    result = sphere_volume_parallel1(n, d, tasks)
    stop = pc()
    print(f"Parallel time is {stop-start}. The average volume is {result}")

    #Ex4
    # n = 1000000
    # d = 11
    # start = pc()
    # vol = sphere_volume(n,d)
    # stop = pc()
    # print(f"Ex4: Sequential time of {d} and {n}: {stop-start}. The volume is {vol}.")
    # print("What is parallel time?")
    # start = pc()
    # vol = sphere_volume_parallel2(n, d)
    # stop = pc()
    # print(vol)
    # print(f"Parallel time is {stop-start}. The average volume is {vol}")
    
    

if __name__ == '__main__':
	main()
