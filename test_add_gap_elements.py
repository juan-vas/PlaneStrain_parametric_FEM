import pandas as pd
from write_bdf.functions import create_element_index
import numpy as np
from sample_gap_laminate import sample_gap_laminate
import test_create_tria_elements as t
import matplotlib.pyplot as plt
from make_geometry.interfaces import Laminate, Gap

######################### INPUT #############################
element_index = pd.read_csv('study_element_index.csv', index_col=False)
node_index = pd.read_csv('study_node_index.csv', index_col= False)
defect = sample_gap_laminate.defect.ply_with_defect_index

######################### METHOD ############################
# Define the gap area
# Remove elements in the gap area
# Consider removing nodes in the gap area
# Eliminate node repetitions

def assign_gap_elements(element_index : pd.DataFrame, node_index : pd.DataFrame):
    fig, ax = plt.subplots()
    gap_nodes = node_index[node_index['curve_id'] > 90]
    curve_connections = np.array([[998, 106], [106, 110],  [1101, 105], [105,988],
                                [1012,1032], [1032, 1109],[1102, 1031],[1031, 1011],
                                [991, 1012], [1011, 981], [992, 109],  [109, 982],
                                [993, 1022], [1021, 983], [1022, 1042],[1041, 1021],
                                [1042, 1110],[1112, 1041],[999, 108],  [108, 111],
                                [1111, 107], [107, 989]])
    tria_distributions = ['balanced',   'balanced', 'balanced', 'balanced',
                        'balanced',   'left',     'right',    'balanced',
                        'left',       'left',     'balanced', 'balanced',
                        'right',      'right',    'balanced', 'balanced',
                        'balanced',   'left',     'balanced', 'balanced',
                        'balanced',   'balanced']
    counter = 0
    for pairing in curve_connections:
        curve_a = gap_nodes[gap_nodes['curve_id'] == pairing[0]].reset_index(drop= True)
        curve_a = curve_a.sort_values(by = 'x')
        curve_b = gap_nodes[gap_nodes['curve_id'] == pairing[1]].reset_index(drop= True)
        curve_b = curve_b.sort_values(by = 'x')
        ax = t.assign_gap_elements(curve_a, curve_b, element_index, 105, 0.6, ax, tria_distributions[counter])
        counter += 1

    element_index = element_index.astype({'element_id' : int, 'pid' : int, 'node_a' : int, 'node_b' : int, 
                    'node_c' : int, 'fvf' : float
                    })
    plt.show()
    plt.close()
    return element_index

    ######################### OUTPUT #############################
plt.close()
print(element_index[element_index['pid'] == 105])
ac = assign_gap_elements(element_index, node_index)
print(ac[ac['pid'] == 105])
