import numpy as np
import matplotlib.pyplot as plt

##################### INPUT ########################
y = np.arange(-10, 11, 1)
x = y ** 2
##################### MRTHOD #######################
def split_bezier(x_curve, y_curve):
    tip = max(x_curve)
    isleft = True
    if (tip == x_curve[0]) | (tip == x_curve[-1]):
        tip = min(x_curve)
        isleft = False
    x_curve_A = []
    y_curve_A = []
    x_curve_B = []
    y_curve_B = []
    n_points = len(x_curve)
    counter = 0
    while counter < (n_points - 1):
        if x_curve[counter] == tip:
            x_curve_A.append(x_curve[counter])
            y_curve_A.append(y_curve[counter])
            x_curve_B.append(x_curve[counter])
            y_curve_B.append(y_curve[counter])
            counter += 1
        elif x_curve[counter] > x_curve[counter + 1]:
            x_curve_A.append(x_curve[counter])
            y_curve_A.append(y_curve[counter])
            counter += 1
        else:
            x_curve_B.append(x_curve[counter])
            y_curve_B.append(y_curve[counter])
            counter += 1
    if isleft == False:
        x_curve_A, x_curve_B = x_curve_B, x_curve_A
        y_curve_A, y_curve_B = y_curve_B, y_curve_A
    return x_curve_A, y_curve_A, x_curve_B, y_curve_B

##################### OUTPUT ###################################
x1, y1, x2, y2 = split_bezier(x, y)
fig, ax = plt.subplots()
ax.plot(x,y)
ax.scatter(x1, y1)
ax.scatter(x2, y2)
plt.show()
plt.close()