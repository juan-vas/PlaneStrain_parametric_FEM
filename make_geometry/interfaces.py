from make_geometry import functions as f
from make_geometry import gap_functions as gap_f
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
#
class Defect:
    def __init__(self, ply_with_defect_index: int, defect_width: float, defect_type: int):
        self.ply_with_defect_index = ply_with_defect_index
        self.defect_width = defect_width
        self.defect_type = defect_type

    def display_defect_type(self):
        if self.defect_type == 0:
            print("The Laminate has a convex Ondulation Defect")
        if self.defect_type == 1:
            print("The Laminate has a concave Ondulation Defect")
        if self.defect_type == 2:
            print("The Laminate has a Gap defect")

class Gap(Defect):
    def __init__(self, ply_with_defect_index, defect_width, defect_type):
        super().__init__(ply_with_defect_index, defect_width, defect_type)
        ####################### GAP PROPERTIES #########################
        self.delta_frac = 0.12
        self.c_gap = 0.95 * defect_width
        self.smooth = 0.3
        self.return_frac = 0.85
        self.eps_end_frac = 0.03
        self.clearance_tolerance = 0.002
        self.num_points_bezier = 600
        self.kmin = 0.35
        self.max_iterations = 28
        self.k_common = None

        ######################## POINTS OF INTERSECTION ########################
        self.center = None
        self.gap_limit_left = None
        self.gap_limit_rigth = None
        self.x_intersection_left = None
        self.x_intersection_right = None

        self.y_intersection_left_down = None
        self.y_intersection_left_up = None
        self.y_intersection_right_down = None
        self.y_intersection_right_up = None

        ############################## GAP GEOMETRY #############################
        # ID  .... CURVE NAME
        # ::::::::::::::::::::::::
        # 098 .... UPPER_PLY_LIMIT
        # 099 .... LOWER_PLY_LIMIT
        # 101 .... BEZIER_LEFT
        # 102 .... BEZIER_RIGHT
        # 103 .... INTERNAL_BEZIER_LEFT
        # 104 .... INTERNAL_BEZIER_RIGHT
        # 105 .... AUX_PLY_GAP_LEFT_UP
        # 106 .... AUX_PLY_GAP_LEFT_DOWN
        # 107 .... AUX_PLY_GAP_RIGHT_UP
        # 108 .... AUX_PLY_GAP_RIGHT_DOWN
        # 109 .... AUX_LINE_BETWEEN_BEZIERS
        # 110 .... AUX_PLY_GAP_LEFT_MIDDLE
        # 111 .... AUX_PLY_GAP_RIGHT_MIDDLE

        self.x_curve_98 = None
        self.y_curve_98 = None
        self.x_curve_98L = None
        self.y_curve_98L = None
        self.x_curve_98M = None
        self.y_curve_98M = None
        self.x_curve_98R = None
        self.y_curve_98R = None
        self.x_curve_98XL = None
        self.y_curve_98XL = None
        self.x_curve_98XR = None
        self.y_curve_98XR = None
        self.x_curve_99 = None
        self.y_curve_99 = None
        self.x_curve_99L = None
        self.y_curve_99L = None
        self.x_curve_99M = None
        self.y_curve_99M = None
        self.x_curve_99R = None
        self.y_curve_99R = None
        self.x_curve_99XL = None
        self.y_curve_99XL = None
        self.x_curve_99XR = None
        self.y_curve_99XR = None
        self.x_curve_101 = None
        self.y_curve_101 = None
        self.x_curve_101A = None
        self.y_curve_101A = None
        self.x_curve_101B = None
        self.y_curve_101B = None
        self.x_curve_102 = None
        self.y_curve_102 = None
        self.x_curve_102A = None
        self.y_curve_102A = None
        self.x_curve_102B = None
        self.y_curve_102B = None
        self.x_curve_103 = None
        self.y_curve_103 = None
        self.x_curve_103A = None
        self.y_curve_103A = None
        self.x_curve_103B = None
        self.y_curve_103B = None
        self.x_curve_104 = None
        self.y_curve_104 = None
        self.x_curve_104A = None
        self.y_curve_104A = None
        self.x_curve_104B = None
        self.y_curve_104B = None
        self.x_curve_105 = None
        self.y_curve_105 = None
        self.x_curve_106 = None
        self.y_curve_106 = None
        self.x_curve_107 = None
        self.y_curve_107 = None
        self.x_curve_108 = None
        self.y_curve_108 = None
        self.x_curve_109 = None
        self.y_curve_109 = None
        self.x_curve_110 = None
        self.y_curve_110 = None
        self.x_curve_110A = None
        self.y_curve_110A = None
        self.x_curve_110B = None
        self.y_curve_110B = None
        self.x_curve_1109 = None
        self.y_curve_1109 = None
        self.x_curve_111 = None
        self.y_curve_111 = None
        self.x_curve_111A = None
        self.y_curve_111A = None
        self.x_curve_111B = None
        self.y_curve_111B = None
        self.x_curve_1110 = None
        self.y_curve_1110 = None

class Ondulation(Defect):
    def __init__(self, ply_with_defect_index, defect_width, defect_type):
            super().__init__(ply_with_defect_index, defect_width, defect_type)

class Laminate:
    def __init__(self, number_of_plies : int, defect : Defect):
        self.number_of_plies = number_of_plies
        self.ply_thickness = 0.125
        self.ply_width = 6
        self.number_of_points = 200
        self.x = np.tile(np.linspace(0, self.ply_width, self.number_of_points), (self.number_of_plies + 1, 1))
        ply_heigths = np.linspace(0, self.number_of_plies * self.ply_thickness, self.number_of_plies + 1)
        self.y = np.repeat(ply_heigths[:, np.newaxis], self.number_of_points, axis=1)
        self.y_auxiliary = None
        self.defect = defect
       
def check_input_validity(number_of_plies, ply_with_defect_index, defect_width, defect_type):
    f.check_input_validity(number_of_plies, ply_with_defect_index, defect_width, defect_type)
    
def create_defect(ply_with_defect_index : int, 
                  defect_width : float,
                  defect_index : int) -> Defect:
    registry = {0: Ondulation,
                1 : Ondulation,
                2: Gap}
    subclass = registry.get(defect_index, Defect)
    return subclass(ply_with_defect_index, defect_width, defect_index)

def apply_ondulation(Laminate: Laminate, Defect : Defect):
    x = Laminate.x
    y = Laminate.y
    ply_thickness = Laminate.ply_thickness
    gap_width = Defect.defect_width
    ply_with_defect_index = Defect.ply_with_defect_index
    defect_type = Defect.defect_type
    if defect_type == 1: 
        is_concave = True
    else: is_concave = False
    flawed_ply = f.get_max_ondulation(x[0], gap_width)
    if max(flawed_ply) > (ply_thickness * 0.95): 
        raise ValueError('Maximum ondulation for convex ondulation invalid')
    flawed_laminate =f.apply_ondulation(y, flawed_ply, ply_with_defect_index, is_concave)
    Laminate.y = flawed_laminate
    return Laminate
    
def apply_gap(Laminate : Laminate, Gap : Gap):
    # Calculate points of intersection

    Gap.center = Laminate.ply_width / 2
    Gap.gap_limit_left = Gap.center - Gap.defect_width / 2
    Gap.gap_limit_rigth = Gap.center + Gap.defect_width / 2
    delta = min(max(Gap.delta_frac * Gap.defect_width, 1e-6), 0.49 * Gap.defect_width)

    Gap.x_intersection_left = Gap.gap_limit_left + delta
    Gap.x_intersection_right = Gap.gap_limit_rigth - delta

    x_points = Laminate.x[0]
    y_points_down = Laminate.y[Gap.ply_with_defect_index - 1]
    y_points_up = Laminate.y[Gap.ply_with_defect_index]

    Gap.y_intersection_left_down = gap_f.get_gap_intersection(Gap.x_intersection_left, x_points, y_points_down)
    Gap.y_intersection_left_up = gap_f.get_gap_intersection(Gap.x_intersection_left, x_points, y_points_up)
    Gap.y_intersection_right_down = gap_f.get_gap_intersection(Gap.x_intersection_right, x_points, y_points_down)
    Gap.y_intersection_right_up = gap_f.get_gap_intersection(Gap.x_intersection_right, x_points, y_points_up)

    # Get gap curves
    k_left = gap_f.get_bisection(x0= Gap.x_intersection_left,
                                 y0= Gap.y_intersection_left_down,
                                 y1= Gap.y_intersection_left_up,
                                 dir= +1,
                                 c_gap= Gap.c_gap,
                                 smooth= Gap.smooth,
                                 xgrid= Laminate.x[0],
                                 y_low_vec= Laminate.y[Gap.ply_with_defect_index - 1],
                                 y_up_vec= Laminate.y[Gap.ply_with_defect_index],
                                 gap_LR= np.array([Gap.x_intersection_left, Gap.gap_limit_rigth]),
                                 tol= Gap.clearance_tolerance,
                                 npt= Gap.num_points_bezier,
                                 kmin= Gap.kmin,
                                 max_iter= Gap.max_iterations,
                                 return_frac= Gap.return_frac,
                                 eps_end_frac= Gap.eps_end_frac)

    k_right = gap_f.get_bisection(x0= Gap.x_intersection_right,
                                 y0= Gap.y_intersection_right_down,
                                 y1= Gap.y_intersection_right_up,
                                 dir= -1,
                                 c_gap= Gap.c_gap,
                                 smooth= Gap.smooth,
                                 xgrid= Laminate.x[0],
                                 y_low_vec= Laminate.y[Gap.ply_with_defect_index - 1],
                                 y_up_vec= Laminate.y[Gap.ply_with_defect_index],
                                 gap_LR= np.array([Gap.gap_limit_left, Gap.x_intersection_right]),
                                 tol= Gap.clearance_tolerance,
                                 npt= Gap.num_points_bezier,
                                 kmin= Gap.kmin,
                                 max_iter= Gap.max_iterations,
                                 return_frac= Gap.return_frac,
                                 eps_end_frac= Gap.eps_end_frac)
    # Force common k
    Gap.k_common = min(k_left, k_right)

    # Generate both gap borders using k_common
    x_bezier_left, y_bezier_left = gap_f.generate_spline_with_fixed_k(x0= Gap.x_intersection_left,
                                                       y0= Gap.y_intersection_left_down,
                                                       y1= Gap.y_intersection_left_up,
                                                       dir= +1,
                                                       c_gap= Gap.c_gap,
                                                       k_fixed= Gap.k_common,
                                                       smooth= Gap.smooth,
                                                       return_frac= Gap.return_frac,
                                                       eps_end_frac= Gap.eps_end_frac,
                                                       xgrid= Laminate.x[0],
                                                       y_up_vec= Laminate.y[Gap.ply_with_defect_index],
                                                       npt= Gap.num_points_bezier)

    x_bezier_right, y_bezier_right = gap_f.generate_spline_with_fixed_k(x0= Gap.x_intersection_right,
                                                       y0= Gap.y_intersection_right_down,
                                                       y1= Gap.y_intersection_right_up,
                                                       dir= -1,
                                                       c_gap= Gap.c_gap,
                                                       k_fixed= Gap.k_common,
                                                       smooth= Gap.smooth,
                                                       return_frac= Gap.return_frac,
                                                       eps_end_frac= Gap.eps_end_frac,
                                                       xgrid= Laminate.x[0],
                                                       y_up_vec= Laminate.y[Gap.ply_with_defect_index],
                                                       npt= Gap.num_points_bezier)

    Gap.x_curve_101 = x_bezier_left
    Gap.y_curve_101 = y_bezier_left
    Gap.x_curve_102 = x_bezier_right
    Gap.y_curve_102 = y_bezier_right

def plot_geometry(Laminate:Laminate, target_directory: None):
    x = Laminate.x[0]
    y = Laminate.y
    #
    defect = Laminate.defect
    if isinstance(Laminate.defect, Gap):
        x_left = defect.x_curve_101
        y_left = defect.y_curve_101
        x_right = defect.x_curve_102
        y_right = defect.y_curve_102

        fig, ax = f.plot_geometry(x, y, x_left, y_left, x_right, y_right)
    else: 
        fig,ax = f.plot_geometry(x,y)

    if target_directory != None: 
        plot_filename = target_directory + r"\laminate_geometry.png"
        plt.savefig(plot_filename)    
    # plt.show()
    return ax

def create_auxiliary_curves(Laminate : Laminate, target_directory : None, ax : Axes):
    if target_directory != None: 
        plot_filename = target_directory + r"\auxiliary_geometry.png"
    else: plot_filename = None
    x = Laminate.x
    y = Laminate.y
    defect = Laminate.defect
    auxiliary_curves = f.create_internal_auxiliary_curves(x, y)
    # if isinstance(defect, Gap):
    #     ply_with_defect_index = defect.ply_with_defect_index
    #     auxiliary_curves = np.delete(auxiliary_curves, [(ply_with_defect_index - 1) * 2, (ply_with_defect_index - 1) * 2 + 1], axis=0)
    Laminate.y_auxiliary = auxiliary_curves
    f.plot_auxiliary_curves(x[0], auxiliary_curves, ax)
    #
    if isinstance(defect, Gap):
        # 1) Get curves from the laminate
        x_curve_98 = Laminate.x[0]
        y_curve_98 = Laminate.y[defect.ply_with_defect_index]
        x_curve_99 = Laminate.x[0]
        y_curve_99 = Laminate.y[defect.ply_with_defect_index - 1]

        # 2) Get gap curves
        x_curve_101A, y_curve_101A, x_curve_101B, y_curve_101B = f.split_bezier(defect.x_curve_101, defect.y_curve_101)
        x_curve_102A, y_curve_102A, x_curve_102B, y_curve_102B = f.split_bezier(defect.x_curve_102, defect.y_curve_102)


        # 3) Generate auxiliary internal bezier curves
        height_base = (defect.ply_with_defect_index - 1) * Laminate.ply_thickness
        height_1 = height_base + Laminate.ply_thickness * 1/4
        height_2 = height_base + Laminate.ply_thickness * 2/3
        y_up_vec_internal = np.ones(np.size(x[0])) * height_2
        x_curve_103, y_curve_103 = gap_f.generate_spline_with_fixed_k(x0= defect.x_intersection_left,
                                                                  y0= height_1,
                                                                  y1= height_2,
                                                                  dir= +1,
                                                                  c_gap= 0.5 * defect.c_gap,
                                                                  k_fixed= defect.k_common,
                                                                  smooth= defect.smooth,
                                                                  return_frac= defect.return_frac,
                                                                  eps_end_frac= defect.eps_end_frac,
                                                                  xgrid= Laminate.x[0],
                                                                  y_up_vec= y_up_vec_internal,
                                                                  npt= defect.num_points_bezier)
        x_curve_104, y_curve_104 = gap_f.generate_spline_with_fixed_k(x0= defect.x_intersection_right,
                                                                  y0= height_1,
                                                                  y1= height_2,
                                                                  dir= -1,
                                                                  c_gap= 0.5 * defect.c_gap,
                                                                  k_fixed= defect.k_common,
                                                                  smooth= defect.smooth,
                                                                  return_frac= defect.return_frac,
                                                                  eps_end_frac= defect.eps_end_frac,
                                                                  xgrid= Laminate.x[0],
                                                                  y_up_vec= y_up_vec_internal,
                                                                  npt= defect.num_points_bezier)
        
        ax.plot(x_curve_103, y_curve_103, color = "k", linewidth = 0.3)
        ax.plot(x_curve_104, y_curve_104, color = "k", linewidth = 0.3)
        if plot_filename != None: plt.savefig(plot_filename)
        x_curve_103A, y_curve_103A, x_curve_103B, y_curve_103B = f.split_bezier(x_curve_103, y_curve_103)
        x_curve_104A, y_curve_104A, x_curve_104B, y_curve_104B = f.split_bezier(x_curve_104, y_curve_104)

        # 4) To facilitate element assignment later on, extend curves 103 & 104 such that: 
        #       min(x_curve_101A) == min(x_curve_103A)
        #       min(x_curve_101B) == min(x_curve_103B)
        #       max(x_curve_102A) == max(x_curve_104A)
        #       max(x_curve_102B) == max(x_curve_104B)
        add_to_103A = [x for x in x_curve_101A if (x >= min(x_curve_101A)) & (x < min(x_curve_103A))]
        x_curve_103A =  x_curve_103A + add_to_103A
        y_curve_103A =  y_curve_103A + [max(y_curve_103A)] * len(add_to_103A)
        add_to_103B = [x for x in x_curve_101A if (x >= min(x_curve_101B)) & (x < min(x_curve_103B))]
        x_curve_103B = add_to_103B + x_curve_103B
        y_curve_103B = [min(y_curve_103B)] * len(add_to_103B) + y_curve_103B
        add_to_104A = [x for x in x_curve_102A if (x <= max(x_curve_102A)) & (x > max(x_curve_104A))]
        x_curve_104A = x_curve_104A + add_to_104A
        y_curve_104A = y_curve_104A + [max(y_curve_104A)] * len(add_to_104A)
        add_to_104B = [x for x in x_curve_102A if (x <= max(x_curve_102B)) & (x > max(x_curve_104B))]
        x_curve_104B = add_to_104B + x_curve_104B
        y_curve_104B = [min(y_curve_104B)] * len(add_to_104B) + y_curve_104B
        
        # 5) To facilitate element assignment later on, extract auxiliary curves 98L, 98M, 98R, 99L, 99M & 99R
        x_curve_98 = edit_line(x_curve_98, min(x_curve_101A))
        x_curve_98 = edit_line(x_curve_98, max(x_curve_102A))
        x_curve_99 = edit_line(x_curve_99, min(x_curve_101B))
        x_curve_99 = edit_line(x_curve_99, max(x_curve_102B))

        Laminate.x[defect.ply_with_defect_index] = x_curve_98
        Laminate.x[defect.ply_with_defect_index - 1] = x_curve_99

        m_indexes = np.where( (x_curve_98 > max(x_curve_101A)) & (x_curve_98 < min(x_curve_102A)) )[0]
        m_indexes = m_indexes[3:-3]
        x_curve_98M = x_curve_98[m_indexes]
        y_curve_98M = y_curve_98[m_indexes]

        l_indexes = np.where( (x_curve_98 >= min(x_curve_101A)) & (x_curve_98 <= min(x_curve_98M)) )[0]
        x_curve_98L = [min(x_curve_101A)] + list(x_curve_98[l_indexes])
        y_curve_98L = [max(y_curve_101A)] + list(y_curve_98[l_indexes])
        
        xl_indexes = np.where( (x_curve_98 <= min(x_curve_101A)) )[0]
        x_curve_98XL = list(x_curve_98[xl_indexes])
        y_curve_98XL = list(y_curve_98[xl_indexes])

        r_indexes = np.where( (x_curve_98 >= max(x_curve_98M)) & (x_curve_98 <= max(x_curve_102A)) )[0]
        x_curve_98R = list(x_curve_98[r_indexes]) + [max(x_curve_102A)]
        y_curve_98R = list(y_curve_98[r_indexes]) + [max(y_curve_102A)]
       
        xr_indexes = np.where( (x_curve_98 >= max(x_curve_102A)) )[0]
        x_curve_98XR = list(x_curve_98[xr_indexes])
        y_curve_98XR = list(y_curve_98[xr_indexes])

        x_curve_99M = x_curve_98M
        y_curve_99M = len(x_curve_99M) * [min(y_curve_99)]

        l_indexes = np.where( (x_curve_99 >= min(x_curve_101B)) & (x_curve_99 <= min(x_curve_98M)) )[0]
        x_curve_99L = [min(x_curve_101B)] + list(x_curve_99[l_indexes])
        y_curve_99L = [min(y_curve_101B)] + list(y_curve_99[l_indexes])
        
        xl_indexes = np.where( (x_curve_99 <= min(x_curve_101B)) )[0]
        x_curve_99XL = list(x_curve_99[xl_indexes])
        y_curve_99XL = list(y_curve_99[xl_indexes])

        r_indexes = np.where( (x_curve_99 >= max(x_curve_98M)) & (x_curve_99 <= max(x_curve_102B)) )[0]
        x_curve_99R = list(x_curve_99[r_indexes]) + [max(x_curve_102B)]
        y_curve_99R = list(y_curve_99[r_indexes]) + [min(y_curve_102B)]
        
        xr_indexes = np.where( (x_curve_99 >= max(x_curve_102B)) )[0]
        x_curve_99XR = list(x_curve_99[xr_indexes])
        y_curve_99XR = list(y_curve_99[xr_indexes])

        # Define curves 105, 106, 107 & 108
        x_curve_105 = list(x_curve_98)
        x_curve_105 = np.array(x_curve_105)
        x_curve_105 = x_curve_105[x_curve_105 <= min(x_curve_101A)]
        y_curve_105 = np.ones(len(x_curve_105)) * max(y_curve_103A)

        x_curve_106 = x_curve_98[x_curve_98 < min(x_curve_103B)]
        x_curve_106 = list(x_curve_106) + [min(x_curve_103B)]
        y_curve_106 = np.ones(len(x_curve_106)) * min(y_curve_103B)

        x_curve_107 = x_curve_98[x_curve_98 > max(x_curve_104A)]
        x_curve_107 = list(x_curve_107) + [max(x_curve_104A)]
        y_curve_107 = np.ones(len(x_curve_107)) * max(y_curve_104A)

        x_curve_108 = x_curve_98[x_curve_98 > max(x_curve_104B)]
        x_curve_108 = [max(x_curve_104B)] + list(x_curve_108)
        y_curve_108 = np.ones(len(x_curve_108)) * min(y_curve_104B)

        x_curve_109 = np.array([max(x_curve_101B)] + list(x_curve_98M) + [min(x_curve_102B)])
        y_curve_109 = [max(y_curve_101B)] + list((np.array(y_curve_98M) + np.array(y_curve_99M)) / 2) + [max(y_curve_102B)]

        x_curve_110 = x_curve_98[x_curve_98 < min(x_curve_103B)]
        x_curve_110 = list(x_curve_110) + [min(x_curve_103B)]
        y_curve_110 = np.ones(len(x_curve_110)) * max(y_curve_103B)

        x_curve_110B = np.array(x_curve_110)
        x_curve_110B = x_curve_110B[x_curve_110B >= min(x_curve_103A)]
        y_curve_110B = np.ones(len(x_curve_110B)) * max(y_curve_110)
        
        x_curve_110A = np.array(x_curve_110)
        x_curve_110A = x_curve_110A[x_curve_110A < min(x_curve_103A)]
        x_curve_110A = list(x_curve_110A) + [x_curve_110B[0]]
        y_curve_110A = np.ones(len(x_curve_110A)) * max(y_curve_110)

        x_curve_1109 = [x_curve_110[-1]]
        y_curve_1109 = [y_curve_110[-1]]

        x_curve_111 = x_curve_98[x_curve_98 > max(x_curve_104B)]
        x_curve_111 = [max(x_curve_104B)] + list(x_curve_111)
        y_curve_111 = np.ones(len(x_curve_111)) * max(y_curve_104B)

        x_curve_111B = np.array(x_curve_111)
        x_curve_111B = x_curve_111B[x_curve_111B <= max(x_curve_104A)]
        y_curve_111B = np.ones(len(x_curve_111B)) * max(y_curve_111)

        x_curve_111A = np.array(x_curve_111)
        x_curve_111A = x_curve_111A[x_curve_111A > max(x_curve_104A)]
        x_curve_111A = [x_curve_111B[-1]] + list(x_curve_111A)
        y_curve_111A = np.ones(len(x_curve_111A)) * max(y_curve_111)

        x_curve_1110 = [x_curve_111[0]]
        y_curve_1110 = [y_curve_111[0]]

        # In curves 101 and 102 remove 2nd-to-last point, add 4 points.
        x_curve_101A, y_curve_101A = f.interpolate_gap_curves(x_curve_98, x_curve_101A, y_curve_101A, 3)
        x_curve_101B, y_curve_101B = f.interpolate_gap_curves(x_curve_98, x_curve_101B, y_curve_101B, 3)
        x_curve_102A, y_curve_102A = f.interpolate_gap_curves(x_curve_98, x_curve_102A, y_curve_102A, 3)
        x_curve_102B, y_curve_102B = f.interpolate_gap_curves(x_curve_98, x_curve_102B, y_curve_102B, 3)

        # Make sure curves 103 and 104 have the same number of nodes as curves 101 and 102
        x_curve_103A, y_curve_103A = f.get_nodes_of_interest(x_curve_103A, y_curve_103A, len(x_curve_101A))
        x_curve_103B, y_curve_103B = f.get_nodes_of_interest(x_curve_103B, y_curve_103B, len(x_curve_101B))
        x_curve_104A, y_curve_104A = f.get_nodes_of_interest(x_curve_104A, y_curve_104A, len(x_curve_102A))
        x_curve_104B, y_curve_104B = f.get_nodes_of_interest(x_curve_104B, y_curve_104B, len(x_curve_102B))


        defect.x_curve_98 = x_curve_98
        defect.y_curve_98 = y_curve_98
        defect.x_curve_98L = x_curve_98L
        defect.y_curve_98L = y_curve_98L
        defect.x_curve_98M = x_curve_98M
        defect.y_curve_98M = y_curve_98M
        defect.x_curve_98R = x_curve_98R
        defect.y_curve_98R = y_curve_98R
        defect.x_curve_98XL = x_curve_98XL
        defect.y_curve_98XL = y_curve_98XL
        defect.x_curve_98XR = x_curve_98XR
        defect.y_curve_98XR = y_curve_98XR
        defect.x_curve_99 = x_curve_99
        defect.y_curve_99 = y_curve_99
        defect.x_curve_99L = x_curve_99L
        defect.y_curve_99L = y_curve_99L
        defect.x_curve_99M = x_curve_99M
        defect.y_curve_99M = y_curve_99M
        defect.x_curve_99R = x_curve_99R
        defect.y_curve_99R = y_curve_99R
        defect.x_curve_99XL = x_curve_99XL
        defect.y_curve_99XL = y_curve_99XL
        defect.x_curve_99XR = x_curve_99XR
        defect.y_curve_99XR = y_curve_99XR
        defect.x_curve_101A = x_curve_101A
        defect.y_curve_101A = y_curve_101A
        defect.x_curve_101B = x_curve_101B
        defect.y_curve_101B = y_curve_101B
        defect.x_curve_102A = x_curve_102A
        defect.y_curve_102A = y_curve_102A
        defect.x_curve_102B = x_curve_102B
        defect.y_curve_102B = y_curve_102B
        defect.x_curve_103 = x_curve_103
        defect.y_curve_103 = y_curve_103
        defect.x_curve_103A = x_curve_103A
        defect.y_curve_103A = y_curve_103A
        defect.x_curve_103B = x_curve_103B
        defect.y_curve_103B = y_curve_103B
        defect.x_curve_104 = x_curve_104
        defect.y_curve_104 = y_curve_104
        defect.x_curve_104A = x_curve_104A
        defect.y_curve_104A = y_curve_104A
        defect.x_curve_104B = x_curve_104B
        defect.y_curve_104B = y_curve_104B
        defect.x_curve_105 = x_curve_105
        defect.y_curve_105 = y_curve_105
        defect.x_curve_106 = x_curve_106
        defect.y_curve_106 = y_curve_106
        defect.x_curve_107 = x_curve_107
        defect.y_curve_107 = y_curve_107
        defect.x_curve_108 = x_curve_108
        defect.y_curve_108 = y_curve_108
        defect.x_curve_109 = x_curve_109
        defect.y_curve_109 = y_curve_109
        defect.x_curve_110 = x_curve_110
        defect.y_curve_110 = y_curve_110
        defect.x_curve_110A = x_curve_110A
        defect.y_curve_110A = y_curve_110A
        defect.x_curve_110B = x_curve_110B
        defect.y_curve_110B = y_curve_110B
        defect.x_curve_1109 = x_curve_1109
        defect.y_curve_1109 = y_curve_1109
        defect.x_curve_111 = x_curve_111
        defect.y_curve_111 = y_curve_111
        defect.x_curve_111A = x_curve_111A
        defect.y_curve_111A = y_curve_111A
        defect.x_curve_111B = x_curve_111B
        defect.y_curve_111B = y_curve_111B
        defect.x_curve_1110 = x_curve_1110
        defect.y_curve_1110 = y_curve_1110

        fig2, ax2 = plt.subplots()
        # ax2.plot(x_curve_98, y_curve_98)
        ax2.plot(x_curve_98L, y_curve_98L)
        ax2.plot(x_curve_98M, y_curve_98M)
        ax2.plot(x_curve_98R, y_curve_98R)
        ax2.plot(x_curve_98XL, y_curve_98XL)
        ax2.plot(x_curve_98XR, y_curve_98XR)
        # ax2.plot(x_curve_99, y_curve_99)
        ax2.plot(x_curve_99L, y_curve_99L)
        ax2.plot(x_curve_99M, y_curve_99M)
        ax2.plot(x_curve_99R, y_curve_99R)
        ax2.plot(x_curve_99XL, y_curve_99XL)
        ax2.plot(x_curve_99XR, y_curve_99XR)
        ax2.plot(x_curve_101A, y_curve_101A)
        ax2.plot(x_curve_101B, y_curve_101B)
        ax2.plot(x_curve_102A, y_curve_102A)
        ax2.plot(x_curve_102B, y_curve_102B)
        ax2.plot(x_curve_103A, y_curve_103A)
        ax2.plot(x_curve_103B, y_curve_103B)
        ax2.plot(x_curve_104A, y_curve_104A)
        ax2.plot(x_curve_104B, y_curve_104B)
        ax2.plot(x_curve_105, y_curve_105)
        ax2.plot(x_curve_106, y_curve_106)
        ax2.plot(x_curve_107, y_curve_107)
        ax2.plot(x_curve_108, y_curve_108)
        ax2.plot(x_curve_109, y_curve_109)
        ax2.plot(x_curve_110, y_curve_110)
        ax2.plot(x_curve_111, y_curve_111)

        ax2.scatter(x_curve_98L,y_curve_98L)
        ax2.scatter(x_curve_98M, y_curve_98M)
        ax2.scatter(x_curve_98R, y_curve_98R)
        ax2.scatter(x_curve_99L,y_curve_99L)
        ax2.scatter(x_curve_99M,y_curve_99M)
        ax2.scatter(x_curve_99R, y_curve_99R)
        ax2.scatter(x_curve_101A, y_curve_101A)
        ax2.scatter(x_curve_101B, y_curve_101B)
        ax2.scatter(x_curve_102A, y_curve_102A)
        ax2.scatter(x_curve_102B, y_curve_102B)
        ax2.scatter(x_curve_103A, y_curve_103A)
        ax2.scatter(x_curve_103B, y_curve_103B)
        ax2.scatter(x_curve_104A, y_curve_104A)
        ax2.scatter(x_curve_104B, y_curve_104B)
        ax2.scatter(x_curve_105, y_curve_105)
        ax2.scatter(x_curve_106,y_curve_106)
        ax2.scatter(x_curve_107, y_curve_107)
        ax2.scatter(x_curve_108, y_curve_108)
        ax2.scatter(x_curve_109, y_curve_109)
        ax2.scatter(x_curve_110A, y_curve_110A)
        ax2.scatter(x_curve_110B, y_curve_110B)
        ax2.scatter(x_curve_111A, y_curve_111A)
        ax2.scatter(x_curve_111B, y_curve_111B)

        ax2.set_xlim(min(x_curve_101A) - 0.25, max(x_curve_102A) + 0.25)

        if target_directory != None:
            plot_gap_filename = target_directory + r"\auxiliary_gap_geometry.png" 
            fig2.savefig(plot_gap_filename)
    plt.close()

def edit_line(a : np.array, b: float):
    b = [b]
    a1 = a[a < b]
    a2 = a[a >= b]
    if (b[0] - a1[-1]) < (a2[0] - b[0]):
        a1 = a1[:-1]
        a1 = np.concatenate([a1, b])
    else:
        a2 = a2[1:]
        a2 = np.concatenate([b, a2])
    a = np.concatenate([a1, a2])
    return a