from write_bdf import functions as f
from make_geometry.interfaces import Laminate, Gap
import pandas as pd
from create_material.interfaces import Material
import numpy as np
import matplotlib.pyplot as plt
#
def create_ply_index(laminate_sequence : list):
    ply_index = f.create_ply_index(laminate_sequence)
    return ply_index

def prepare_case_control():
    case_control_collection = f.prepare_case_control()
    return case_control_collection

def prepare_material(material_index : pd.DataFrame):
    material_collection = f.prepare_nastran_materials(material_index)
    return material_collection

def create_property_index(laminate_sequence: list, Laminate : Laminate):
    ply_thickness = Laminate.ply_thickness
    defect = Laminate.defect
    if isinstance(defect, Gap):
        defect_type = 1
    else: defect_type = 0
    property_index = f.create_property_index(laminate_sequence, ply_thickness, defect_type)
    return property_index

def prepare_node_index(Laminate: Laminate):
    x = Laminate.x
    y = Laminate.y
    y_auxiliary = Laminate.y_auxiliary
    defect = Laminate.defect
    number_of_plies = Laminate.number_of_plies
    node_index = []
    total_number_of_nodes = 0
    counter = 0
    curve_label = 0
    for elem in y:
        num_nodes_per_curve = len(elem)
        node_index = f.prepare_node_index(x[counter], y[counter], node_index, curve_label, True)
        curve_label += 1

        if counter != number_of_plies:
            node_index = f.prepare_node_index(x[counter], y_auxiliary[2 * counter], node_index, curve_label, False)
            curve_label += 1
            node_index = f.prepare_node_index(x[counter], y_auxiliary[2 * counter + 1], node_index, curve_label, False)
            curve_label += 1
        total_number_of_nodes = total_number_of_nodes + num_nodes_per_curve
        counter +=1

    if isinstance(Laminate.defect, Gap):
        x_curve_98 = defect.x_curve_98
        y_curve_98 = defect.y_curve_98
        x_curve_98L = defect.x_curve_98L
        y_curve_98L = defect.y_curve_98L
        x_curve_98M = defect.x_curve_98M
        y_curve_98M = defect.y_curve_98M
        x_curve_98R = defect.x_curve_98R
        y_curve_98R = defect.y_curve_98R
        x_curve_98XL = defect.x_curve_98XL
        y_curve_98XL = defect.y_curve_98XL
        x_curve_98XR = defect.x_curve_98XR
        y_curve_98XR = defect.y_curve_98XR
        x_curve_99 = defect.x_curve_99
        y_curve_99 = defect.y_curve_99
        x_curve_99L = defect.x_curve_99L
        y_curve_99L = defect.y_curve_99L
        x_curve_99M = defect.x_curve_99M
        y_curve_99M = defect.y_curve_99M
        x_curve_99R = defect.x_curve_99R
        y_curve_99R = defect.y_curve_99R
        x_curve_99XL = defect.x_curve_99XL
        y_curve_99XL = defect.y_curve_99XL
        x_curve_99XR = defect.x_curve_99XR
        y_curve_99XR = defect.y_curve_99XR
        x_curve_101A = defect.x_curve_101A
        y_curve_101A = defect.y_curve_101A
        x_curve_101B = defect.x_curve_101B
        y_curve_101B = defect.y_curve_101B
        x_curve_102A = defect.x_curve_102A
        y_curve_102A = defect.y_curve_102A
        x_curve_102B = defect.x_curve_102B
        y_curve_102B = defect.y_curve_102B
        x_curve_103A = defect.x_curve_103A
        y_curve_103A = defect.y_curve_103A
        x_curve_103B = defect.x_curve_103B
        y_curve_103B = defect.y_curve_103B
        x_curve_104A = defect.x_curve_104A
        y_curve_104A = defect.y_curve_104A
        x_curve_104B = defect.x_curve_104B
        y_curve_104B = defect.y_curve_104B
        x_curve_105 =defect.x_curve_105
        y_curve_105 = defect.y_curve_105
        x_curve_106 = defect.x_curve_106
        y_curve_106 = defect.y_curve_106
        x_curve_107 = defect.x_curve_107
        y_curve_107 = defect.y_curve_107
        x_curve_108 = defect.x_curve_108
        y_curve_108 = defect.y_curve_108
        x_curve_109 = defect.x_curve_109
        y_curve_109 = defect.y_curve_109
        x_curve_110 = defect.x_curve_110
        y_curve_110 = defect.y_curve_110
        x_curve_110A = defect.x_curve_110A
        y_curve_110A = defect.y_curve_110A
        x_curve_110B = defect.x_curve_110B
        y_curve_110B = defect.y_curve_110B
        x_curve_1109 = defect.x_curve_1109
        y_curve_1109 = defect.y_curve_1109
        x_curve_111 = defect.x_curve_111
        y_curve_111 = defect.y_curve_111
        x_curve_111A = defect.x_curve_111A
        y_curve_111A = defect.y_curve_111A
        x_curve_111B = defect.x_curve_111B
        y_curve_111B = defect.y_curve_111B
        x_curve_1110 = defect.x_curve_1110
        y_curve_1110 = defect.y_curve_1110

        x_gap_curves = [x_curve_98XL, x_curve_98L, x_curve_98M, x_curve_98R, x_curve_98XR, x_curve_99XL, x_curve_99L, x_curve_99M, 
                        x_curve_99R, x_curve_99XR,x_curve_101A, x_curve_101B, x_curve_102A, x_curve_102B, x_curve_103A, x_curve_103B, 
                        x_curve_104A, x_curve_104B, x_curve_105, x_curve_106, x_curve_107, x_curve_108, 
                        x_curve_109, x_curve_110, x_curve_110A, x_curve_110B, x_curve_1109, x_curve_111, x_curve_111A, x_curve_111B, x_curve_1110        
        ]
        y_gap_curves = [y_curve_98XL, y_curve_98L, y_curve_98M, y_curve_98R, y_curve_98XR, y_curve_99XL, y_curve_99L, y_curve_99M, y_curve_99R, y_curve_99XR,
                        y_curve_101A, y_curve_101B, y_curve_102A, y_curve_102B, y_curve_103A, y_curve_103B, y_curve_104A, y_curve_104B,
                        y_curve_105, y_curve_106, y_curve_107, y_curve_108, y_curve_109, y_curve_110, y_curve_110A, y_curve_110B, y_curve_1109,y_curve_111, y_curve_111A, y_curve_111B, y_curve_1110
        ]
        gap_curve_ids = [988,981,982,983, 989, 998, 991, 992, 993, 999, 1011, 1012, 1021, 1022, 1031, 1032, 1041, 1042, 105, 106, 107, 108, 109, 110,1101,1102,1109,111,1111,1112,1110]

        counter = 0
        while counter < len(x_gap_curves):
            num_nodes_per_curve = len(x_gap_curves[counter])
            node_index = f.prepare_node_index(x_gap_curves[counter], y_gap_curves[counter], node_index, gap_curve_ids[counter], False)
            total_number_of_nodes = total_number_of_nodes + num_nodes_per_curve
            counter += 1

    node_index = pd.DataFrame(data=node_index,
                              columns=['node_id', 'x', 'y', 'curve_id', 'is_boundary'])
    node_index[['x', 'y']] = node_index[['x', 'y']].astype(float).round(6)
    node_index['node_id'] = node_index.groupby(['x','y'])['node_id'].transform('first')
    node_index.to_csv('study_node_index.csv', index=False,float_format='%.6f')
    return node_index

def create_element_index(node_index : pd.DataFrame, ply_index : pd.DataFrame, laminate : Laminate, fvf_0):
    # First, create elements that do not belong to the gap area. 
    element_index= pd.DataFrame(columns=["element_id", "pid", "node_a", "node_b", "node_c", "node_d", "fvf"])
    ply_thickness = laminate.ply_thickness
    number_of_curves = node_index[node_index['curve_id'] < 90]['curve_id'].max()
    counter = 0
    while counter < number_of_curves:
        curve_a = node_index[node_index['curve_id'] == counter].reset_index(drop= True)
        curve_b = node_index[node_index['curve_id'] == counter + 1].reset_index(drop= True)
        bottom_curve_id = curve_a.loc[0,'curve_id']
        if curve_a.loc[0,'is_boundary'] == True:
            corresponding_ply_id = ply_index[ply_index['bottom_curve_id'] == bottom_curve_id].reset_index(drop= True)
            pid = corresponding_ply_id.loc[0,'pid']
        f.create_element_index(curve_a, curve_b, element_index, pid, ply_thickness, fvf_0)
        counter += 1
    element_index = element_index.astype({'element_id' : int, 'pid' : int, 'node_a' : int, 'node_b' : int, 
                'node_c' : int, 'node_d' : int, 'fvf' : float
                })
    #element_index.to_csv('sample_element_index.csv', index=False)
    return element_index

def delete_elements_from_gap_ply(laminate : Laminate, element_index : pd.DataFrame):
    ply_with_defect_index = laminate.defect.ply_with_defect_index
    pid_defect = 100 + ply_with_defect_index
    element_index_filtered = element_index[element_index['pid'] != pid_defect].reset_index(drop=True)
    return pid_defect, element_index_filtered

def assign_gap_elements(element_index : pd.DataFrame, node_index : pd.DataFrame, pid_defect, target_directory):
    fig,  ax = plt.subplots()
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
    pid_distributions = [pid_defect, pid_defect, pid_defect, pid_defect,
                         pid_defect, pid_defect, pid_defect, pid_defect,
                         1, 1, 1, 1,
                         1, 1, pid_defect, pid_defect,
                         pid_defect, pid_defect, pid_defect, pid_defect,
                         pid_defect, pid_defect]
    counter = 0
    for pairing in curve_connections:
        curve_a = gap_nodes[gap_nodes['curve_id'] == pairing[0]].reset_index(drop= True)
        curve_a = curve_a.sort_values(by = 'x')
        curve_b = gap_nodes[gap_nodes['curve_id'] == pairing[1]].reset_index(drop= True)
        curve_b = curve_b.sort_values(by = 'x')
        ax = f.assign_gap_elements(curve_a, curve_b, element_index, pid_distributions[counter], 0.6, ax, tria_distributions[counter])
        counter += 1
    ax.set_xlim(2.3, 3.7)
    filename = target_directory + r'\gap_elements_preview.png'
    plt.savefig(filename)
    plt.close()

    cols = ['node_a', 'node_b', 'node_c']
    sorted_combos = pd.DataFrame(np.sort(element_index[cols].values, axis = 1), index= element_index.index)
    unique_elements = element_index[~sorted_combos.duplicated(keep='first')].reset_index(drop=True)

    unique_elements = unique_elements.astype({'element_id' : int, 'pid' : int, 'node_a' : int, 'node_b' : int, 
                    'node_c' : int, 'fvf' : float
                    })
    return unique_elements

def update_material(material : Material, element_index: pd.DataFrame, ply_index: pd.DataFrame,
                    material_index: pd.DataFrame, property_index:pd.DataFrame, ply_thickness):
    element_index = f.update_material(material, element_index, ply_index,
                                      material_index, property_index, ply_thickness)
    return element_index

def prepare_pshell(property_index : pd.DataFrame):
    pshell_collection = f.prepare_pshell(property_index)
    return pshell_collection

def prepare_grid(node_index : pd.DataFrame):
    unique_nodes = node_index.drop_duplicates(subset=['node_id'], keep='first')
    grid_collection = f.prepare_grid(unique_nodes)
    return grid_collection

def prepare_set(node_index : pd.DataFrame):
    unique_nodes = node_index.drop_duplicates(subset=['node_id'], keep='first')
    nodes_all = unique_nodes
    set_id_all = ['900100', 'ALL_NODES']
    set_collection = f.prepare_set(node_index = nodes_all, set_id= set_id_all)

    nodes_left = unique_nodes[unique_nodes['x'] == 0]
    set_id_left = ['900101', "LEFT_EDGE"]
    set_collection_left = f.prepare_set(node_index= nodes_left, set_id= set_id_left)

    nodes_right = unique_nodes[unique_nodes['x'] == unique_nodes['x'].max()]
    set_id_right = ['900103', 'RIGHT_EDGE']
    set_collection_right = f.prepare_set(node_index= nodes_right, set_id= set_id_right)

    nodes_left_bottom = unique_nodes[(unique_nodes['x'] == 0) & (unique_nodes['y'] == 0)]
    set_id_left_bottom = ['900102', 'LEFT_BOTTOM_NODE']
    set_collection_left_bottom = f.prepare_set(node_index= nodes_left_bottom, set_id= set_id_left_bottom)

    set_collection = set_collection + set_collection_left + set_collection_right + set_collection_left_bottom

    return set_collection

def prepare_loaddef():
    loaddef_collection = f.prepare_loaddef()
    return loaddef_collection

def prepare_spc():
    spc_collection_z = f.prepare_spc(900099, 900100, 3, 0.0)
    spc_collection_x_left = f.prepare_spc(900099, 900101,1, 0.0)
    spc_collection_y = f.prepare_spc(900099, 900102, 2, 0.0)
    spc_collection_x_right = f.prepare_spc(900099,900103, 1, 0.0)
    spc_collection_disp = f.prepare_spc(900040, 900103, 1, 0.12)
    spc_collection = spc_collection_z + spc_collection_x_left + spc_collection_y + spc_collection_x_right + spc_collection_disp
    return spc_collection

def prepare_cquad4(element_index : pd.DataFrame):
    quad_index = element_index[element_index['node_d'].notnull()]
    quad_index = quad_index.astype({'node_d' : int})
    cquad_collection = f.prepare_cquad4(quad_index)
    return cquad_collection

def prepare_tria(element_index : pd.DataFrame):
    tria_index = element_index[element_index['node_d'].isnull()]
    print(tria_index)
    tria_collection = f.prepare_tria(tria_index)
    return tria_collection

def format_nastran_line(collection):
    collection = f.format_nastran_line(collection)
    return collection

def write_bdf(filename, collection):
    f.write_bdf(filename, collection)
