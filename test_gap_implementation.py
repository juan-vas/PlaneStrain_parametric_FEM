from make_geometry.make_geometry import make_geometry
from make_geometry.interfaces import Defect
from make_geometry.interfaces import Gap
import choose_laminate as cl
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
####################### INPUT #########################
workspace = r"C:\Users\juanv\Documents\Work\01 Politecnico de Madrid\99 TFM\16 Gap implementation\\"
# 1) QI-8   : [45/0/-45/90]s
laminate_choice = 1

ply_with_defect_index = 5
defect_width = 1.0
# Defect Type
## Ondulation Convex   : 0
## Ondulation Concave  : 1
## Gap                 : 2
defect_type = 2

laminate_sequence = cl.choose_laminate(laminate_choice)
number_of_plies = len(laminate_sequence)
flawed_laminate = make_geometry(workspace, number_of_plies, ply_with_defect_index, defect_width, defect_type)
defect = flawed_laminate.defect


######################### METHOD ##################################
def plot_auxiliary_gap_curves(defect : Gap, filename):
    x_curve_98 = defect.x_curve_98
    y_curve_98 = defect.y_curve_98
    x_curve_98L = defect.x_curve_98L
    y_curve_98L = defect.y_curve_98L
    x_curve_98M = defect.x_curve_98M
    y_curve_98M = defect.y_curve_98M
    x_curve_98R = defect.x_curve_98R
    y_curve_98R = defect.y_curve_98R
    x_curve_99 = defect.x_curve_99
    y_curve_99 = defect.y_curve_99
    x_curve_99L = defect.x_curve_99L
    y_curve_99L = defect.y_curve_99L
    x_curve_99M = defect.x_curve_99M
    y_curve_99M = defect.y_curve_99M
    x_curve_99R = defect.x_curve_99R
    y_curve_99R = defect.y_curve_99R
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
    x_curve_106B = defect.x_curve_106B
    y_curve_106B = defect.y_curve_106B
    x_curve_107 = defect.x_curve_107
    y_curve_107 = defect.y_curve_107
    x_curve_108 = defect.x_curve_108
    y_curve_108 = defect.y_curve_108
    x_curve_108B = defect.x_curve_108B
    y_curve_108B = defect.y_curve_108B
    x_curve_109 = defect.x_curve_109
    y_curve_109 = defect.y_curve_109
    x_curve_110 = defect.x_curve_110
    y_curve_110 = defect.y_curve_110
    x_curve_111 = defect.x_curve_111
    y_curve_111 = defect.y_curve_111

    fig2, ax2 = plt.subplots()
    ax2.plot(x_curve_98, y_curve_98)
    ax2.plot(x_curve_98L, y_curve_98L)
    ax2.plot(x_curve_98M, y_curve_98M)
    ax2.plot(x_curve_98R, y_curve_98R)
    ax2.plot(x_curve_99, y_curve_99)
    ax2.plot(x_curve_99L, y_curve_99L)
    ax2.plot(x_curve_99M, y_curve_99M)
    ax2.plot(x_curve_99R, y_curve_99R)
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
    ax2.plot(x_curve_106B, y_curve_106B)
    ax2.plot(x_curve_107, y_curve_107)
    ax2.plot(x_curve_108, y_curve_108)
    ax2.plot(x_curve_108B, y_curve_108B)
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
    ax2.scatter(x_curve_106B, y_curve_106B)
    ax2.scatter(x_curve_107, y_curve_107)
    ax2.scatter(x_curve_108, y_curve_108)
    ax2.scatter(x_curve_108B, y_curve_108B)
    ax2.scatter(x_curve_109, y_curve_109)
    ax2.scatter(x_curve_110, y_curve_110)
    ax2.scatter(x_curve_111, y_curve_111)

    plt.legend()
    plt.savefig(filename)
    plt.close()