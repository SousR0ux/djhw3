from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=128)
    subject = models.CharField(max_length=128)
    def __str__(self):
        return f'{self.name} ({self.subject})'

class Student(models.Model):
    name = models.CharField(max_length=128)
    group = models.CharField(max_length=32, blank=True)  # если в данных есть group
    teachers = models.ManyToManyField(Teacher, related_name='students', blank=True)
    def __str__(self):
        return self.name
