import numpy as np

a = np.array([1, 2, 3, 4, 5])
b = np.zeros(5)
c = np.ones((2, 3))
d = np.arange(0, 10, 2)
e = np.linspace(0, 1, 5)
f = np.random.rand(3)

print(f"array: {a}")
print(f"zeros: {b}")
print(f"ones: {c}")
print(f"arange: {d}")
print(f"linspace: {e}")
print(f"random: {f}")

x = np.array([1, 2, 3, 4])
y = np.array([10, 20, 30, 40])

print(f"x = {x}")
print(f"y = {y}")

print(f"x + y = {x + y}")
print(f"x * 2 = {x * 2}")

print(f"sqare of x = {np.sqrt(x)}")
print(f"sum of x = {np.sum(x)}")
print(f"mean of x = {np.mean(x)}")
print(f"max of x = {np.max(x)}")
