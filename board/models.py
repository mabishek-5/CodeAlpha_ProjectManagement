from django.db import models
class Task(models.Model):
    STATUS_CHOICES=[("todo","To do"),("doing","In progress"),("done","Done")]
    title=models.CharField(max_length=150)
    description=models.TextField(blank=True)
    assignee=models.CharField(max_length=80,blank=True)
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default="todo")
    due_date=models.DateField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
