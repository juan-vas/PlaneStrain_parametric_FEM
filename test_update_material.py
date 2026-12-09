import pandas as pd
from create_material.interfaces import Material
from materials import hexply_8552_ud
import copy

######################### INPUT ###################################
material = Material(hexply_8552_ud)
element_index = pd.read_csv('study_element_index.csv',index_col=False)
ply_index = pd.read_csv('sample_ply_index.csv',index_col=False, sep=';')
material_index = pd.read_csv('material_db.csv',index_col=False)
property_index = pd.read_csv('sample_property_index.csv',index_col=False)
ply_thickness = 0.125


########################## METHOD ######################################
def update_material(material : Material, element_index : pd.DataFrame, 
                    ply_index : pd.DataFrame, material_index : pd.DataFrame,
                    property_index : pd.DataFrame, ply_thickness
                    ):
    fvf_original = material.fvf
    df_orientations = ply_index[['fiber_angle', 'pid']]
    element_index = pd.merge(
        left= element_index,
        right= df_orientations,
        how= 'left',
        on= 'pid'
    )
    pid = 201 # Property code for modified property
    mid = 2001
    for row in element_index.itertuples():
        if (element_index.loc[row[0], 'fvf'] < fvf_original) & (int(element_index.loc[row[0], 'pid']) < 200):
            new_fvf = element_index.loc[row[0], 'fvf']
            fiber_angle = int(element_index.loc[row[0], 'fiber_angle'])
            new_material = copy.copy(material)
            new_material.modify_by_fvf(new_fvf)
            new_material.mid = mid
            new_material.get_rotated_ply(fiber_angle, ply_thickness, material_index)
            new_property_name = f"PLY_{fiber_angle:02d}_deg FVF_{new_fvf}"
            new_property = [pid, new_property_name, new_material.mid, ply_thickness]
            property_index.loc[len(property_index)] = new_property
            element_index.loc[element_index[(element_index['fvf'] == new_fvf) & (element_index['fiber_angle']==fiber_angle)].index, 'pid'] = pid
            pid += 1
            mid += 1
    return element_index

################################ OUTPUT ##########################################
output = update_material(material, element_index, ply_index, material_index, property_index, ply_thickness)
result = output[output['pid'] == 1]
# result = output['pid'].unique()
print(result)