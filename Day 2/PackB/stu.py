class Student:
    def __init__(self,sid,sname,garde):
        self.sid = sid
        self.sname = sname
        self.garde = garde

    def displaystu(self):
        print(self.sid,self.sname,self.garde)
