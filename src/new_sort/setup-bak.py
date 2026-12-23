from excel_functions.repeat_students import get_exempt_students
from new_sort.classes import Student
from new_sort.classes import Group
import os
import csv
import glob
import logging
import tempfile
import new_sort.settings as settings

from pathlib import Path
from shutil import copy
from os import path

def setup(data_dir_path:str, exempt_student_file: str|None) -> tuple[dict[int, Student], list[Group]]:
    try:
        logger = logging.getLogger("my_app.new_sort.setup")
        logger.setLevel("INFO")

        students_csv_file:str = get_students_csv_file(data_dir_path)

        #Get list of exempt students
        exempt_students: list[int] = []
        if exempt_student_file:
            exempt_students: list[int] = get_exempt_students(exempt_student_file)
        assert len(exempt_students) == 0 or all(isinstance(i, int) for i in exempt_students)

        #Set group parameters
        num_of_attendees:int = set_group_parameters(students_csv_file, len(exempt_students), logger)
        
        #Create groups
        groups: list[Group] = create_groups(num_of_attendees, len(exempt_students), logger)

        #Assign groups to students
        cours_participants: dict[int, Student] = get_students_and_assign_groups(students_csv_file, exempt_students, groups, logger)

        return {cours_participants, groups}
    except:
        raise


def get_students_csv_file(data_dir_path:str):
    logger = logging.getLogger("my_app.new_sort.setup")
    logger.setLevel("INFO")

    #Get path to csv file with students
    fpaths: list[str] = glob.glob(f"{data_dir_path}/*.csv")
    if(len(fpaths) > 1):
        logger.critical(f"Found {len(fpaths)} .csv files, there can only be one!")
        raise FileNotFoundError
    elif(len(fpaths) == 0):
        logger.warning("No .csv file found when parsing cours participants!")
        raise FileNotFoundError
    
    return fpaths[0]


def set_group_parameters(students_csv_file: str, exempts_num: int, logger: logging.Logger) -> int:
    #Get number of attending and exempt students
    with open(students_csv_file) as f:
        rows = sum(1 for line in f)
    total_num_of_students = rows - 1
    num_of_attendees  = total_num_of_students - exempts_num

    #Set number of groups or number of students per group depending on preset
    if settings.preset_group_num:
        settings.min_students_per_group = num_of_attendees // settings.num_of_groups
    else:
        settings.num_of_groups = num_of_attendees // settings.min_students_per_group
    settings.max_students_per_group = settings.min_students_per_group + 1

    if num_of_attendees > settings.num_of_groups * ( settings.max_students_per_group ):
        logger.warning(f"Not enough space in groups for all students.\nNumber of attendees: {num_of_attendees}\nNumber of groups: {settings.num_of_groups}\nNumber of students per group:{settings.min_students_per_group}")
        raise ValueError()
    
    return num_of_attendees


def create_groups(num_of_attendees:int, exempts_num: int, logger: logging.Logger) -> list[Group]:
    #Groups will be in a list with group_0 for exempt students
    groups = []
    
    #Add group_0 for exempt students
    group = Group('G0', exempts_num)
    groups.append(group)

    #Create remaning non zero groups
    num_of_overflow_students = num_of_attendees % settings.min_students_per_group
    k = 1
    for i in range(settings.num_of_groups):
        if num_of_overflow_students == 0: k = 0
        else: num_of_overflow_students -= 1
        groups.append(Group(f"G{i+1}", settings.min_students_per_group + k))

    return groups


def get_students_and_assign_groups(students_csv_file:str, exempt_students: list[int], groups: list[Group], logger: logging.Logger) -> dict[int, Student]:
    cours_participants: dict[int, Student] = {}
    
    try:
        # Create a temporary file in the same directory so os.replace() works reliably
        temp_dir = os.path.dirname(students_csv_file)
        fd, temp_path = tempfile.mkstemp(dir=temp_dir, text=True)

        with open(students_csv_file, 'r', newline='', encoding='utf-8') as infile, \
            open(fd, 'w', newline='', encoding='utf-8') as outfile:
            
            reader = csv.reader(infile)
            writer = csv.writer(outfile)

            # Copy header
            header = next(reader)
            writer.writerow(header)

            #Get group_0
            group_0 = next((x for x in groups if x.group_label == "G0"), None)
            if group_0 is None:
                logger.critical("Unexpected error!")
                raise ValueError(f"No group found with label 'G0'.")
            
            #Get first group
            group_index = 1
            group = next((x for x in groups if x.group_label == f"G{group_index}"), None)
            if group is None:
                logger.critical("Unexpected error!")
                raise ValueError(f"No group found with label 'G{group_index}'.")

            row = next(reader, None)  # Grab the first data row (or None if empty)

            #Iterate over all rows aka students
            while row is not None:
                #Every row contains: ime, prezime, email, jmbag, grupa
                if not isinstance(row[0], str) or not isinstance(row[1], str) or "@" not in row[2] or not row[3].isnumeric():
                    logger.warning("Wrong data in .csv file!")
                    raise ValueError(students_csv_file)

                #Check if group is full, get next group if full
                if len(group.students) == group.group_size:
                    group_index += 1
                    group = next((x for x in groups if x.group_label == f"G{group_index}"), None)
                    if group is None:
                        logger.critical("Unexpected error!")
                        raise ValueError(f"No group found with label 'G{group_index}'.")

                #Check if student is exempt and add to corresponding group
                if row[3] in exempt_students:
                    student = Student(name=row[0], surname=row[1], email=row[2], jmbag=row[3], group=group_0)
                    group_0.students.append(student)
                    cours_participants[student.jmbag] = student
                    row[-1] = '0'
                    writer.writerow(row)
                else:
                    student = Student(name=row[0], surname=row[1], email=row[2], jmbag=row[3], group=group)
                    group.students.append(student)
                    cours_participants[student.jmbag] = student
                    row[-1] = group_index
                    writer.writerow(row)
                row = next(reader, None)  # Advance to the next row
                
        # Overwrite the original file with the completed temporary file
        os.replace(temp_path, students_csv_file)

        return cours_participants
    
    except Exception:
        logger.critical('Unexpected error!')
        # Clean up the temp file if anything goes wrong
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


