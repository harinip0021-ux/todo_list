from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Task(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    assignee = models.CharField(max_length=100)

    due_date = models.DateField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)

    priority = models.CharField(
        max_length=10,
        choices=[
            ('Low', 'Low'),
            ('Medium', 'Medium'),
            ('High', 'High'),
        ],
        default='Medium'
    )

    status = models.CharField(
        max_length=15,
        choices=[
            ('To Do', 'To Do'),
            ('In Progress', 'In Progress'),
            ('Completed', 'Completed'),
        ],
        default='To Do'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title
