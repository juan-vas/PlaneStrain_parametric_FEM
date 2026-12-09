import pandas as pd

###################### INPUT ##########################
node_index = pd.read_csv('study_node_index.csv',index_col=False)
unique_nodes = node_index.drop_duplicates(subset=['node_id'], keep='first')
print(unique_nodes.tail())