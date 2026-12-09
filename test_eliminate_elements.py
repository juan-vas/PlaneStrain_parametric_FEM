import pandas as pd
from sample_gap_laminate import sample_gap_laminate
from make_geometry.interfaces import Laminate
######################## INPUT ##############################
element_index = pd.read_csv('study_element_index.csv', index_col=False)

######################## METHOD #############################
def delete_elements_from_gap_ply(laminate : Laminate, element_index : pd.DataFrame):
    ply_with_defect_index = laminate.defect.ply_with_defect_index
    pid_defect = 100 + ply_with_defect_index
    element_index = element_index[element_index['pid'] != pid_defect]
    return pid_defect, element_index

######################## OUTPUT #############################
print(element_index[element_index['pid'] == 105])
po, element_index = delete_elements_from_gap_ply(sample_gap_laminate, element_index)
print(element_index[element_index['pid'] == 105])

