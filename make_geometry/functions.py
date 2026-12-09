import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.axes import Axes

############# FUNCTIONS: GEOMETRY ##############
def check_input_validity(number_of_plies, ply_index, defect_width, defect_type : int):
    if not isinstance(number_of_plies, int):
        print("Unvalid Input: Number of plies needs to be an integer")
        sys.exit()
    
    if not number_of_plies > 1:
        print("Unvalid Input: Number of plies needs to be greater than one")
        sys.exit()

    if not isinstance(ply_index, int):
        print("Unvalid Input: Ply index needs to be an integer")
        sys.exit()

    if not ((ply_index > 1) and (ply_index < number_of_plies)):
        print("Unvalid Input: The index of the ply with the defect must be " \
        "greater than 1 and less than the total number of plies")
        sys.exit()

    if not (defect_width < 5.0 and defect_width >= 0.0):
        print("Unvalid Input: Defect width needs to be 0 < x < 5 mm")
        sys.exit()

    if not ((defect_type == 0) or (defect_type == 1) or (defect_type == 2)):
        print("Unvalid Input: Unvalid defect type code")
        sys.exit()
    
    print("Inputs are valid")

def get_max_ondulation(x, gap_width):
    beta = 0.05
    amplitude = gap_width * beta

    laminate_width = np.max(x)
    laminate_center = laminate_width / 2
    limit_left = laminate_center - gap_width / 2
    limit_right = laminate_center + gap_width / 2
    y = x
    y = np.where((y > limit_left) & (y < limit_right),
                  0.5 * (1 + np.cos(np.pi * (y - laminate_center) / (gap_width/2) ))
                  , 0)
    result = y * amplitude
    return result

def apply_ondulation(y, flawed_ply, defect_index, is_concave : bool):
    if is_concave == True:
        flawed_ply = -1 * flawed_ply
    alpha = 0.55
    counter = defect_index
    while counter < np.size(y,0):
        a = y[counter]
        b = a - flawed_ply * np.exp(-alpha * (counter - defect_index))
        y[counter] = b
        counter += 1
    return y

def plot_geometry(x, y, x_left = None, y_left = None, x_right = None, y_right = None):
    
    fig, ax = plt.subplots()
    linewidth = 1.0

    i = 0
    while i < y.shape[0]:
        ax.plot(x, y[i], color='k', lw = linewidth)
        i += 1

    ax.plot([0, 0], [np.min(y), np.max(y)], color='k', lw = linewidth)
    ax.plot([np.max(x), np.max(x)], [np.min(y), np.max(y)], color='k', lw = linewidth)

    if x_left is not None:
        ax.plot(x_left, y_left, color = 'k', lw = linewidth)
        ax.plot(x_right, y_right, color = "k", lw = linewidth)

    ax.set_ylim(-0.1 * np.max(y), 1.1 * np.max(y))
    ax.set_aspect('equal', adjustable='datalim')

    # ax.set_title('xxx')
    ax.set_xlabel('x [mm]')
    ax.set_ylabel('y [mm]')
    # plt.show()
    return fig, ax

def create_internal_auxiliary_curves(x, y):
    counter = 0
    number_of_curves = y.shape[0]
    auxiliary_curves = y[0]
    while counter < number_of_curves - 1:
        a = y[counter + 1] - y[counter]
        b = y[counter] + a * 1/3
        c = y[counter] + a * 2/3
        auxiliary_curves = np.concatenate((auxiliary_curves, b,c))
        counter += 1
    num_rows = 2 * number_of_curves - 1
    num_columns = y.shape[1]
    auxiliary_curves = auxiliary_curves.reshape(num_rows,num_columns)
    auxiliary_curves = np.delete(auxiliary_curves, 0, axis= 0)
    return auxiliary_curves

def plot_auxiliary_curves(x, y_auxiliary, ax):
    counter = 0
    linewidth = 0.3
    while counter < y_auxiliary.shape[0]:
        ax.plot(x, y_auxiliary[counter], color = "k", lw = linewidth)
        counter += 1

def create_auxiliary_gap_curves(ax: Axes, x, ply_with_defect_index, ply_thickness, x_intersection_left, x_intersection_right):
    height_base = (ply_with_defect_index - 1) * ply_thickness
    height_1 = height_base + ply_thickness * 1/4
    height_2 = height_base + ply_thickness * 2/3
    x_left = x[(x < x_intersection_left)]
    x_right = x[(x > x_intersection_right)]
    y1_left = np.ones(np.size(x_left)) * height_1
    y1_right = np.ones(np.size(x_right)) * height_1
    y2_left = np.ones(np.size(x_left)) * height_2
    y2_right = np.ones(np.size(x_right)) * height_2
    gap_ply_aux_left = np.array([[x_left], [y1_left], [y2_left]])
    gap_ply_aux_right = np.array([[x_right], [y1_right], [y2_right]])
    ax.plot(x_left, y1_left, color = "k", linewidth = 0.3)
    ax.plot(x_right, y1_right, color = "k", linewidth = 0.3)
    ax.plot(x_left, y2_left, color = "k", linewidth = 0.3)
    ax.plot(x_right, y2_right, color = "k", linewidth = 0.3)
    aux_gap = [x_left, y1_left, y2_left, x_right, y1_right, y2_right]
    return aux_gap

def split_bezier(x_curve:list, y_curve:list):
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

######################### METHOD ##################################
# Get the nodes of interest for curves 101 & 102
def get_nodes_of_interest(x_original_line : list, y_original_line : list, num_points):
    num_points_original = len(x_original_line) - 1
    new_line_indexes = np.round(np.linspace(0, num_points_original, num_points))
    new_line_indexes = [int(x) for x in new_line_indexes]
    x_new_line = np.array(x_original_line)[new_line_indexes]
    y_new_line = np.array(y_original_line)[new_line_indexes]
    return x_new_line, y_new_line

# Define the points of interaction between curve_98 and curves 101 & 102
def interpolate_gap_curves(x_positions, x_curve, y_curve, add_points = 0):
    new_x_positions = [x_curve[-1]]
    number_of_intersections = 0
    for point in x_positions:
        if (point <= max(x_curve)) & (point >= min(x_curve)):
            new_x_positions.append(point)
            number_of_intersections += 1
    new_x_positions.append(x_curve[0])
    new_x_positions = np.array(new_x_positions)
    x_curve = np.array(x_curve)
    y_curve = np.array(y_curve)
    sort_indices = np.argsort(x_curve)
    x = x_curve[sort_indices]
    y = y_curve[sort_indices]
    new_x_positions, new_y_positions = get_nodes_of_interest(x, y, number_of_intersections + add_points)
    # print(number_of_intersections)
    return new_x_positions, new_y_positions

def plot_line_between_bezier(ax, x_left : np.ndarray, y_left : np.ndarray, x_right : np.ndarray, y_right :np.ndarray):
    index_point_1 = np.argmax(x_left)
    index_point_2 = np.argmin(x_right)
    x_point_1 = x_left[index_point_1]
    y_point_1 = y_left[index_point_1]
    x_point_2 = x_right[index_point_2]
    y_point_2 = y_right[index_point_2]
    x_curve_109 = [x_point_1, x_point_2]
    y_curve_109 = [y_point_1, y_point_2]
    ax.plot([x_point_1, x_point_2], [y_point_1, y_point_2], color = "k", linewidth = 0.3)
    return x_curve_109, y_curve_109

