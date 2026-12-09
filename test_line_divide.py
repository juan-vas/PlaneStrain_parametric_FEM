import numpy as np

############################## INPUT ################################
a = list(np.arange(0, 200, 1))
points = 11

############################### METHOD ##################################
def get_nodes_of_interest(original_line : list, num_points):
    num_points_original = len(original_line) - 1
    new_line_indexes = np.round(np.linspace(0, num_points_original, num_points))
    new_line_indexes = [int(x) for x in new_line_indexes]
    new_line = np.array(original_line)[new_line_indexes]
    return new_line

################################ OUTPUT ################################
result = get_nodes_of_interest(a, points)
print(result)

