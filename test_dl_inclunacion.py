import math
a = (0,0)
b = (10,0)
c = (20,1)
d = (10, 1)

def check_rectangle_deformation(a, b, c, d):
    diagonal_1 = math.dist(a, c)
    diagonal_2 = math.dist(b,d) 
    if diagonal_1 <= diagonal_2:
        ratio = diagonal_1 / diagonal_2
        diag_2_longer =  True
    else:
        ratio = diagonal_2 / diagonal_1
        diag_2_longer = False
    if ratio < 0.1: 
        order_edit = True
    else: order_edit = False
    return order_edit, diag_2_longer

result, direction = check_rectangle_deformation(a, b, c, d)
print(f"{result} and {direction}")

