from make_geometry.make_geometry import make_geometry
# we sample a laminate that
# 
sample_gap_laminate = make_geometry(number_of_plies= 8,
                                    ply_with_defect_index=5,
                                    defect_width= 1.0,
                                    defect_type= 2,
                                    target_directory=None)