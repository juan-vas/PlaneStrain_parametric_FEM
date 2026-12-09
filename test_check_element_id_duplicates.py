import pandas as pd

element_index = pd.read_csv('study_element_index.csv', index_col=False)
a = element_index[element_index['element_id'] == 4180]
print(a)