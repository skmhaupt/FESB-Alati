import datetime


class Group:
    def __init__(self, group_label:str, group_size:int, day:str = None, time:str = None, lab:str = None):
        self.group_label: str = group_label
        self.day: str = day
        self.time: str = time
        self.lab: str = lab
        self.group_size: int = int(group_size)
        self.students: list[Student] = []
        if time:
            starttime, endtime = time.split("-",1)
            starttime_h,starttime_m = starttime.split(":",1)
            self.starttime: datetime = datetime.time(hour=int(starttime_h), minute=int(starttime_m))
            endtime_h,endtime_m = endtime.split(":",1)
            self.endtime: datetime = datetime.time(hour=int(endtime_h), minute=int(endtime_m))
        
    def __str__(self):
        #Fix time string
        if self.time=="NaN":
            time = "NaN"
        else:
            time = self.time.replace(' ', '')
            a,b = self.time.split("-")
            time = f"{a} - {b}"
        return f"{self.group_label} - {self.day} {time} ({self.lab})"
    
    def __repr__(self):
        return f"{self.group_label}"

class Student:
    def __init__(self, name: str, surname: str,email: str,jmbag: str, group: Group):
        #student data
        self.name: str = name
        self.surname: str = surname
        self.fullname: str = surname + " " + name
        self.email: str = email
        self.username,_ = email.split("@",1)
        self.jmbag: int = int(jmbag)
        self.group: Group = group
        self.schedule: dict[str, list] = {}

    def __str__(self):
        return f"{self.fullname}({self.jmbag:010}), Username: {self.username}, E-Mail: {self.email}"
    
    def __repr__(self):
        return f"{self.fullname}"
