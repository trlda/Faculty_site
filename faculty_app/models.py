from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=30)
    head_of_department = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name}\n{self.head_of_department}"
    
class Professor(models.Model):
    prof_name = models.CharField(max_length=30)
    position = models.CharField(max_length=30)
    degree = models.CharField(max_length=40)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='Professors')

    def __str__(self):
        return f"{self.prof_name} - {self.position}"


class Programs(models.Model):
    program_name = models.CharField(max_length=70)
    program_code = models.CharField(max_length=3)
    about = models.TextField()
    name_of_the_recruitment_coordinator = models.CharField(max_length=50)
    contact_of_the_recruitment_coordinator = models.CharField(max_length=10)
    id_of_the_graduating_department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='department_details')
    programs_list = models.TextField(help_text="List of disciplines (comma-separated)")

    def __str__(self):
        return f"{self.program_code} - {self.program_name}"
    
    def get_disciplines_list(self):
        return [program_list.strip() for program_list in self.programs_list.split(',') if program_list.strip()]
