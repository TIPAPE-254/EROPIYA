from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

class Module(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()

class Progress(models.Model):
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
