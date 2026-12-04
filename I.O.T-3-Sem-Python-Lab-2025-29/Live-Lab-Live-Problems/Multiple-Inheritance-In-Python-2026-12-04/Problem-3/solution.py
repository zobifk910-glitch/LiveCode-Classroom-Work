# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 3 (Constructor in Two Parent Classes)
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 4, 2026 at 9:59 AM

class father:
    def __init__(self,father_name):
       self.father_name=father_name
class mother:
    def __init__(self,mother_name):
        self.mother_name=mother_name
class child(father,mother):
    def __init__(self,father_name,mother_name):
        father.__init__(self,father_name)
        mother.__init__(self,mother_name)
    def display(self):

         print("father name",self.father_name)
         print("mother name",self.mother_name)
c1=child("rahul","priya")
c1.display()

    



