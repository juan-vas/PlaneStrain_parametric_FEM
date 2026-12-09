import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import math
from matplotlib.axes import Axes

########################### INPUT ###############################
node_index = pd.read_csv('study_node_index.csv', index_col= False)
curve_a = node_index[node_index['curve_id'] == 1021]
curve_a = curve_a.sort_values(by = 'x')
curve_b = node_index[node_index['curve_id'] == 983]
curve_b = curve_b.sort_values(by = 'x')
element_index = pd.read_csv('study_element_index.csv', index_col= False)
########################### METHOD ################################

def assign_gap_elements(curve_a : pd.DataFrame, curve_b : pd.DataFrame, element_index : pd.DataFrame, 
                                  pid : int, fvf_0, ax : Axes, tria_distribution = 'balanced'):
    curve_a = curve_a.reset_index()
    curve_b = curve_b.reset_index()
    element_id = len(element_index) + 1
    number_of_nodes_per_curve_a = curve_a.shape[0]
    number_of_nodes_per_curve_b = curve_b.shape[0]

    # Select reference curve as the curve with less number of nodes
    if number_of_nodes_per_curve_a > number_of_nodes_per_curve_b:
        reference_curve_num_of_nodes = number_of_nodes_per_curve_b
        secondary_curve_num_of_nodes = number_of_nodes_per_curve_a
    else: 
        reference_curve_num_of_nodes = number_of_nodes_per_curve_a
        secondary_curve_num_of_nodes = number_of_nodes_per_curve_b

    min_num_tria = (secondary_curve_num_of_nodes - reference_curve_num_of_nodes)
    max_num_quads = (reference_curve_num_of_nodes - 1)

    sequence_quads = np.zeros(max_num_quads, dtype=int)
    sequence_trias = np.ones(min_num_tria, dtype=int)
    sequence_trias_left = np.ones(math.floor(min_num_tria / 2), dtype=int)  * int(-1)
    sequence_trias_right = np.ones(min_num_tria - math.floor(min_num_tria / 2), dtype=int)

    match tria_distribution:
        case 'balanced':
            sequence = np.concatenate((sequence_trias_left, sequence_quads, sequence_trias_right))
        case 'left':
            sequence = np.concatenate((sequence_trias - 2, sequence_quads))
        case 'right':
            sequence = np.concatenate((sequence_quads, sequence_trias))

    counter_a = 0
    counter_b = 0
    for step in sequence:

        a = curve_a.loc[counter_a, 'node_id']
        if counter_a + 1 < number_of_nodes_per_curve_a: b = curve_a.loc[counter_a + 1, 'node_id']
        if counter_b + 1 < number_of_nodes_per_curve_b: c = curve_b.loc[counter_b + 1, 'node_id']
        d = curve_b.loc[counter_b, 'node_id']

        xa = curve_a.loc[counter_a, 'x']
        if counter_a + 1 < number_of_nodes_per_curve_a: xb = curve_a.loc[counter_a + 1, 'x']
        if counter_b + 1 < number_of_nodes_per_curve_b: xc = curve_b.loc[counter_b + 1, 'x']
        xd = curve_b.loc[counter_b, 'x']

        ya = curve_a.loc[counter_a, 'y']
        if counter_a + 1 < number_of_nodes_per_curve_a: yb = curve_a.loc[counter_a + 1, 'y']
        if counter_b + 1 < number_of_nodes_per_curve_b: yc = curve_b.loc[counter_b + 1, 'y']
        yd = curve_b.loc[counter_b, 'y']

        if step == 0 :
            edit_element, diag2_longer = check_rectangle_deformation((xa,ya), (xb,yb), (xc,yc), (xd,yd))
            if edit_element == False:
                db_entry = [element_id, pid, a, b, c, d, fvf_0]
                element_index.loc[len(element_index)] = db_entry
                element_id += 1
                counter_a += 1
                counter_b += 1
                ax.plot([xa,xb,xc,xd,xa], [ya,yb,yc,yd,ya], color = 'black', linewidth = 1.5)
            else:            
                match diag2_longer:
                    case False:
                        db_entry = [element_id, pid, a, b, d, None, fvf_0]
                        ax.plot([xa,xb,xd,xa], [ya,yb,yd,ya], color = 'black', linewidth = 1.5)
                        element_index.loc[len(element_index)] = db_entry
                        element_id += 1
                        db_entry = [element_id, pid, b, c, d, None, fvf_0]
                        ax.plot([xb,xc,xd,xb], [yb,yc,yd,yb], color = 'black', linewidth = 1.5)
                        element_index.loc[len(element_index)] = db_entry
                        element_id += 1
                        counter_a += 1
                        counter_b += 1
                    case True:
                        db_entry = [element_id, pid, a, c, d, None, fvf_0]
                        ax.plot([xa,xc,xd,xa], [ya,yc,yd,ya], color = 'black', linewidth = 1.5)
                        element_index.loc[len(element_index)] = db_entry
                        element_id += 1
                        db_entry = [element_id, pid, a, b, c, None, fvf_0]
                        ax.plot([xa,xb,xc,xa], [ya,yb,yc,ya], color = 'black', linewidth = 1.5)
                        element_index.loc[len(element_index)] = db_entry
                        element_id += 1
                        counter_a += 1
                        counter_b += 1


        elif (step == -1) & (number_of_nodes_per_curve_a < number_of_nodes_per_curve_b):
            if a == d: 
                db_entry = [element_id, pid, a, b, c, None, fvf_0]
                ax.plot([xa,xb,xc,xa], [ya,yb,yc,ya], color = 'black', linewidth = 1.5)
            else:
                db_entry = [element_id, pid, a, c, d, None, fvf_0]
                ax.plot([xa,xc,xd,xa], [ya,yc,yd,ya], color = 'black', linewidth = 1.5)
            element_index.loc[len(element_index)] = db_entry
            element_id += 1
            counter_b += 1

        elif (step == -1) & (number_of_nodes_per_curve_a > number_of_nodes_per_curve_b):
            if a == d:
                db_entry = [element_id, pid, a, b, c, None, fvf_0]
                ax.plot([xa,xb,xc,xa], [ya,yb,yc,ya], color = 'black', linewidth = 1.5)
            else:
                db_entry = [element_id, pid, a, b, d, None, fvf_0]
                ax.plot([xa,xb,xd,xa], [ya,yb,yd,ya], color = 'black', linewidth = 1.5)
            element_index.loc[len(element_index)] = db_entry
            element_id += 1
            counter_a += 1

        elif (step == 1) & (number_of_nodes_per_curve_a < number_of_nodes_per_curve_b):
            if b == c:
                db_entry = [element_id, pid, a, b, d, None, fvf_0]
                ax.plot([xa,xb,xd,xa], [ya,yb,yd,ya], color = 'black', linewidth = 1.5)
            else:
                db_entry = [element_id, pid, a, c, d, None, fvf_0]
                ax.plot([xa,xc,xd,xa], [ya,yc,yd,ya], color = 'black', linewidth = 1.5)
            element_index.loc[len(element_index)] = db_entry
            element_id += 1
            counter_b += 1

        elif (step == 1) & (number_of_nodes_per_curve_a > number_of_nodes_per_curve_b):
            db_entry = [element_id, pid, a, b, d, None, fvf_0]
            element_index.loc[len(element_index)] = db_entry
            element_id += 1
            counter_a += 1
            ax.plot([xa,xb,xd,xa], [ya,yb,yd,ya], color = 'black', linewidth = 1.5)

    element_index = element_index.astype({'element_id' : int,
                                          'pid': int,
                                          'node_a': int,
                                          'node_b' : int,
                                          'node_c' : int})
    return ax
        
def check_rectangle_deformation(a, b, c, d):
    diagonal_1 = math.dist(a, c)
    diagonal_2 = math.dist(b,d) 
    if diagonal_1 <= diagonal_2:
        ratio = diagonal_1 / diagonal_2
        diag_2_longer =  True
    else:
        ratio = diagonal_2 / diagonal_1
        diag_2_longer = False
    if ratio < 0.2: 
        order_edit = True
    else: order_edit = False
    return order_edit, diag_2_longer



################################# OUTPUT ###########################################
if __name__ == "__main__":
    fig, ax = plt.subplots()
    assign_gap_elements(curve_a, curve_b, element_index, 100, 0.6, ax, 'right')
    element_index = element_index.astype({'element_id' : int,
                                            'pid': int,
                                            'node_a': int,
                                            'node_b' : int,
                                            'node_c' : int})
    # print(element_index.tail())
    plt.show()
    plt.close()

