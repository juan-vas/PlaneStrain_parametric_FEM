import pandas as pd

########################## INPUT #################################
element_index = pd.read_csv('study_element_index.csv', index_col=False)

########################## METHOD ################################
tria_index = element_index[element_index['node_d'].isnull()]
quad_index = element_index[element_index['node_d'].notnull()]
print(tria_index.head())
print(element_index.loc[4526,'node_d'])