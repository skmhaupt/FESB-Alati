#Global variables used in new_sort

def init():
    global preset_group_num, num_of_groups, min_students_per_group, max_students_per_group, override_recommended, ov_min_students_per_group, ov_max_students_per_group

    preset_group_num = True    #Either number of groups or minimum number of students per group have to be set by user, default is number of groups
    num_of_groups = 0       #This number does not include group_0
    min_students_per_group = 0     #Recommended minimum number of students per group
    max_students_per_group = 0     #Recommended maximum number of students per group
    override_recommended = False
    ov_min_students_per_group = 0     #Override minimum number of students per group
    ov_max_students_per_group = 0     #Override maximum number of students per group