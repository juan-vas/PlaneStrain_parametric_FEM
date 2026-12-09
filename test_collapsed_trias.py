import pandas as pd

element_index = pd.read_csv('study_element_index.csv', index_col= False)
trias = element_index[element_index['node_d'].isnull()]
trias = trias[(trias['node_a'] == trias['node_c']) | (trias['node_b'] == trias['node_c']) ]
print(trias)