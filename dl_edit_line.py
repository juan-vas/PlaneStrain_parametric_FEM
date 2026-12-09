import numpy as np

a = np.linspace(0, 10, 11)
b = 5.2

def edit_line(a : np.array, b: float):
    b = [b]
    a1 = a[a < b]
    a2 = a[a >= b]
    if (b[0] - a1[-1]) < (a2[0] - b[0]):
        a1 = a1[:-1]
        a1 = np.concatenate([a1, b])
    else:
        a2 = a2[1:]
        a2 = np.concatenate([b, a2])
    a = np.concatenate([a1, a2])
    return a

result = edit_line(a, b)
print(result)